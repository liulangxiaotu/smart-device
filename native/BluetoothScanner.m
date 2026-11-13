#import <Foundation/Foundation.h>
#import <CoreBluetooth/CoreBluetooth.h>
#import <IOBluetooth/IOBluetooth.h>

extern int IOBluetoothPreferenceGetControllerPowerState(void);
extern void IOBluetoothPreferenceSetControllerPowerState(int state);

@interface ScannerDelegate : NSObject <IOBluetoothDeviceInquiryDelegate, CBCentralManagerDelegate>
@property(nonatomic, strong) NSMutableDictionary *devicesByAddress;
@property(nonatomic, assign) BOOL finished;
@property(nonatomic, assign) BOOL bleReady;
@property(nonatomic, assign) BOOL bleUnavailable;
@property(nonatomic, strong) CBCentralManager *central;
@end

@implementation ScannerDelegate

- (instancetype)init {
  self = [super init];
  if (self) {
    _devicesByAddress = [NSMutableDictionary dictionary];
    _finished = NO;
    _bleReady = NO;
    _bleUnavailable = NO;
  }
  return self;
}

- (void)deviceInquiryDeviceFound:(IOBluetoothDeviceInquiry *)sender device:(IOBluetoothDevice *)device {
  (void)sender;
  NSString *name = [device name];
  NSString *address = [[device addressString] lowercaseString];
  if (!name || [name length] == 0 || !address || [address length] == 0) return;

  self.devicesByAddress[address] = @{
    @"address": [address stringByReplacingOccurrencesOfString:@":" withString:@"-"],
    @"name": name,
    @"paired": @([device isPaired]),
    @"lowEnergy": @NO,
    @"kind": @"Classic",
    @"source": @"inquiry"
  };
}

- (void)deviceInquiryComplete:(IOBluetoothDeviceInquiry *)sender error:(IOReturn)error aborted:(BOOL)aborted {
  (void)sender;
  (void)error;
  (void)aborted;
  self.finished = YES;
  CFRunLoopStop(CFRunLoopGetMain());
}

- (void)centralManagerDidUpdateState:(CBCentralManager *)central {
  if (central.state == CBManagerStatePoweredOn) {
    self.bleReady = YES;
    [central scanForPeripheralsWithServices:nil options:@{ CBCentralManagerScanOptionAllowDuplicatesKey: @NO }];
  } else if (central.state == CBManagerStateUnsupported || central.state == CBManagerStateUnauthorized || central.state == CBManagerStatePoweredOff) {
    self.bleUnavailable = YES;
  }
}

- (void)centralManager:(CBCentralManager *)central
 didDiscoverPeripheral:(CBPeripheral *)peripheral
     advertisementData:(NSDictionary<NSString *, id> *)advertisementData
                  RSSI:(NSNumber *)RSSI {
  (void)central;
  NSString *name = advertisementData[CBAdvertisementDataLocalNameKey] ?: peripheral.name;
  if (!name || [name length] == 0) return;
  NSString *identifier = [[[peripheral identifier] UUIDString] lowercaseString];
  if (!identifier || [identifier length] == 0) return;

  self.devicesByAddress[identifier] = @{
    @"address": identifier,
    @"name": name,
    @"paired": @NO,
    @"lowEnergy": @YES,
    @"kind": @"BLE",
    @"rssi": RSSI,
    @"source": @"ble-scan"
  };
}

@end

static void WriteJSON(id object, NSString *outputPath) {
  NSData *json = [NSJSONSerialization dataWithJSONObject:object options:0 error:nil];
  if (json) {
    if (outputPath && [outputPath length] > 0) {
      [json writeToFile:outputPath atomically:YES];
    } else {
      fwrite([json bytes], 1, [json length], stdout);
    }
  } else {
    fputs("{}", stdout);
  }
}

static int ConnectClassicDevice(NSString *outputPath, NSString *address) {
  NSString *normalizedAddress = [[address stringByReplacingOccurrencesOfString:@"-" withString:@":"] lowercaseString];
  IOBluetoothDevice *device = [IOBluetoothDevice deviceWithAddressString:normalizedAddress];

  if (!device) {
    WriteJSON(@{ @"ok": @NO, @"error": @"找不到这个经典蓝牙设备。" }, outputPath);
    return 1;
  }

  if (![device isPaired]) {
    WriteJSON(@{ @"ok": @NO, @"error": @"这个设备还没有配对，暂时不能直接连接。" }, outputPath);
    return 1;
  }

  if (![device isConnected]) {
    IOReturn result = [device openConnection];
    if (result != kIOReturnSuccess && result != kIOReturnBusy) {
      WriteJSON(@{ @"ok": @NO, @"error": [NSString stringWithFormat:@"经典蓝牙连接失败：0x%08x", result] }, outputPath);
      return 1;
    }
  }

  NSDate *deadline = [NSDate dateWithTimeIntervalSinceNow:8];
  while (![device isConnected] && [deadline timeIntervalSinceNow] > 0) {
    [[NSRunLoop currentRunLoop] runMode:NSDefaultRunLoopMode beforeDate:[NSDate dateWithTimeIntervalSinceNow:0.15]];
  }

  BOOL connected = [device isConnected];
  WriteJSON(@{
    @"ok": @(connected),
    @"name": [device name] ?: @"",
    @"address": [[device addressString] lowercaseString] ?: normalizedAddress,
    @"connected": @(connected),
    @"paired": @([device isPaired]),
    @"error": connected ? @"" : @"连接超时，设备没有响应。"
  }, outputPath);
  return connected ? 0 : 1;
}

static int WritePowerState(NSString *outputPath) {
  BOOL powered = IOBluetoothPreferenceGetControllerPowerState() != 0;
  WriteJSON(@{ @"ok": @YES, @"powered": @(powered) }, outputPath);
  return 0;
}

static int SetPowerState(NSString *outputPath, BOOL powered) {
  IOBluetoothPreferenceSetControllerPowerState(powered ? 1 : 0);
  NSDate *deadline = [NSDate dateWithTimeIntervalSinceNow:4];
  while ([deadline timeIntervalSinceNow] > 0) {
    BOOL current = IOBluetoothPreferenceGetControllerPowerState() != 0;
    if (current == powered) {
      WriteJSON(@{ @"ok": @YES, @"powered": @(current) }, outputPath);
      return 0;
    }
    [[NSRunLoop currentRunLoop] runMode:NSDefaultRunLoopMode beforeDate:[NSDate dateWithTimeIntervalSinceNow:0.12]];
  }
  BOOL current = IOBluetoothPreferenceGetControllerPowerState() != 0;
  WriteJSON(@{ @"ok": @(current == powered), @"powered": @(current), @"error": current == powered ? @"" : @"蓝牙开关没有及时响应。" }, outputPath);
  return current == powered ? 0 : 1;
}

int main(int argc, const char *argv[]) {
  @autoreleasepool {
    NSString *outputPath = argc > 1 ? [NSString stringWithUTF8String:argv[1]] : nil;
    if (argc > 2 && strcmp(argv[2], "--power-state") == 0) {
      return WritePowerState(outputPath);
    }
    if (argc > 3 && strcmp(argv[2], "--power") == 0) {
      NSString *value = [[NSString stringWithUTF8String:argv[3]] lowercaseString];
      return SetPowerState(outputPath, [value isEqualToString:@"on"] || [value isEqualToString:@"true"] || [value isEqualToString:@"1"]);
    }
    if (argc > 3 && strcmp(argv[2], "--connect") == 0) {
      NSString *address = [NSString stringWithUTF8String:argv[3]];
      return ConnectClassicDevice(outputPath, address);
    }

    ScannerDelegate *delegate = [[ScannerDelegate alloc] init];
    IOBluetoothDeviceInquiry *inquiry = [IOBluetoothDeviceInquiry inquiryWithDelegate:delegate];
    [inquiry setInquiryLength:8];
    [inquiry setUpdateNewDeviceNames:YES];
    delegate.central = [[CBCentralManager alloc] initWithDelegate:delegate queue:nil options:@{ CBCentralManagerOptionShowPowerAlertKey: @NO }];

    IOReturn result = [inquiry start];
    if (result == kIOReturnSuccess) {
      NSDate *deadline = [NSDate dateWithTimeIntervalSinceNow:10];
      while (!delegate.finished && [deadline timeIntervalSinceNow] > 0) {
        [[NSRunLoop currentRunLoop] runMode:NSDefaultRunLoopMode beforeDate:deadline];
      }
      if (!delegate.finished) {
        [inquiry stop];
      }
    }
    NSDate *bleDeadline = [NSDate dateWithTimeIntervalSinceNow:8];
    while (!delegate.bleReady && !delegate.bleUnavailable && [bleDeadline timeIntervalSinceNow] > 0) {
      [[NSRunLoop currentRunLoop] runMode:NSDefaultRunLoopMode beforeDate:bleDeadline];
    }
    NSDate *scanDeadline = [NSDate dateWithTimeIntervalSinceNow:8];
    while (delegate.bleReady && [scanDeadline timeIntervalSinceNow] > 0) {
      [[NSRunLoop currentRunLoop] runMode:NSDefaultRunLoopMode beforeDate:scanDeadline];
    }
    [delegate.central stopScan];

    NSArray *devices = [[delegate.devicesByAddress allValues] sortedArrayUsingDescriptors:@[
      [NSSortDescriptor sortDescriptorWithKey:@"name" ascending:YES selector:@selector(localizedCaseInsensitiveCompare:)]
    ]];
    NSData *json = [NSJSONSerialization dataWithJSONObject:devices options:0 error:nil];
    if (json) {
      if (outputPath) {
        [json writeToFile:outputPath atomically:YES];
      } else {
        fwrite([json bytes], 1, [json length], stdout);
      }
    } else {
      fputs("[]", stdout);
    }
  }
  return 0;
}
