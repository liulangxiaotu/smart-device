"use strict";

const fs = require("fs");
const { execFileSync } = require("child_process");
const path = require("path");

const electronApp = path.join(
  __dirname,
  "..",
  "node_modules",
  "electron",
  "dist",
  "Electron.app"
);
const scannerSource = path.join(__dirname, "..", "native", "BluetoothScanner.m");
const scannerApp = path.join(__dirname, "..", "native", "build", "BluetoothScanner.app");
const scannerContents = path.join(scannerApp, "Contents");
const scannerMacOS = path.join(scannerContents, "MacOS");
const scannerExecutable = path.join(scannerMacOS, "BluetoothScanner");

const permissionDescriptions = {
  NSBluetoothAlwaysUsageDescription: "森居蓝牙管家需要使用蓝牙来扫描并连接家中的智能设备。",
  NSBluetoothPeripheralUsageDescription: "森居蓝牙管家需要使用蓝牙来扫描并连接家中的智能设备。"
};

function collectInfoPlists(directory) {
  if (!fs.existsSync(directory)) return [];
  const entries = fs.readdirSync(directory, { withFileTypes: true });
  return entries.flatMap((entry) => {
    const fullPath = path.join(directory, entry.name);
    if (entry.isDirectory()) return collectInfoPlists(fullPath);
    return entry.isFile() && entry.name === "Info.plist" ? [fullPath] : [];
  });
}

function ensurePermission(plistPath) {
  let content = fs.readFileSync(plistPath, "utf8");
  let changed = false;

  Object.entries(permissionDescriptions).forEach(([key, value]) => {
    const keyPattern = new RegExp(`<key>${key}</key>\\s*<string>[\\s\\S]*?</string>`);
    const replacement = `<key>${key}</key>\n\t<string>${value}</string>`;
    if (keyPattern.test(content)) {
      content = content.replace(keyPattern, replacement);
    } else {
      content = content.replace("</dict>", `\t${replacement}\n</dict>`);
    }
    changed = true;
  });

  if (changed) fs.writeFileSync(plistPath, content);
}

collectInfoPlists(electronApp).forEach(ensurePermission);
signElectronApp();
buildScannerApp();

function signElectronApp() {
  if (!fs.existsSync(electronApp)) return;
  execFileSync("/usr/bin/codesign", [
    "--force",
    "--deep",
    "--sign",
    "-",
    electronApp
  ], { stdio: "inherit" });
}

function buildScannerApp() {
  if (!fs.existsSync(scannerSource)) return;
  fs.mkdirSync(scannerMacOS, { recursive: true });
  fs.writeFileSync(path.join(scannerContents, "Info.plist"), `<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
\t<key>CFBundleExecutable</key>
\t<string>BluetoothScanner</string>
\t<key>CFBundleIdentifier</key>
\t<string>com.senju.bluetooth-scanner</string>
\t<key>CFBundleName</key>
\t<string>BluetoothScanner</string>
\t<key>CFBundlePackageType</key>
\t<string>APPL</string>
\t<key>NSBluetoothAlwaysUsageDescription</key>
\t<string>森居蓝牙管家需要使用蓝牙来扫描附近设备。</string>
\t<key>NSBluetoothPeripheralUsageDescription</key>
\t<string>森居蓝牙管家需要使用蓝牙来扫描附近设备。</string>
</dict>
</plist>
`);
  execFileSync("/usr/bin/clang", [
    "-framework",
    "Foundation",
    "-framework",
    "CoreBluetooth",
    "-framework",
    "IOBluetooth",
    scannerSource,
    "-o",
    scannerExecutable
  ], { stdio: "inherit" });
  execFileSync("/usr/bin/codesign", [
    "--force",
    "--deep",
    "--sign",
    "-",
    scannerApp
  ], { stdio: "inherit" });
}
