"use strict";

const { app, BrowserWindow, ipcMain, screen, session } = require("electron");
const { execFile } = require("child_process");
const fs = require("fs");
const os = require("os");
const path = require("path");

let mainWindow = null;
let bluetoothSelection = null;
let layoutWindowState = {
  layout: 1,
  index: -1
};
let defaultWindowBounds = null;

function createWindow() {
  const win = new BrowserWindow({
    width: 1180,
    height: 820,
    minWidth: 260,
    minHeight: 240,
    title: "森居蓝牙管家",
    titleBarStyle: "hiddenInset",
    backgroundColor: "#020806",
    webPreferences: {
      preload: path.join(__dirname, "preload.js"),
      contextIsolation: true,
      nodeIntegration: false
    }
  });

  mainWindow = win;
  win.center();
  defaultWindowBounds = win.getBounds();

  win.webContents.on("select-bluetooth-device", (event, devices, callback) => {
    event.preventDefault();
    bluetoothSelection = callback;
    win.webContents.send("bluetooth-device-list", devices
      .filter(isDisplayableBluetoothDevice)
      .map((device) => ({
        deviceId: device.deviceId,
        deviceName: device.deviceName.trim()
      })));
  });

  ["move", "resize", "blur", "enter-full-screen", "leave-full-screen", "maximize", "unmaximize"].forEach((eventName) => {
    win.on(eventName, () => {
      win.webContents.send("window-layout-changing");
    });
  });

  win.loadFile("index.html");
}

function isDisplayableBluetoothDevice(device) {
  const name = device.deviceName ? device.deviceName.trim() : "";
  return isKnownBluetoothName(name);
}

app.whenReady().then(() => {
  session.defaultSession.setPermissionCheckHandler((_webContents, permission) => {
    return permission === "bluetooth" || permission === "bluetoothScanning";
  });

  session.defaultSession.setDevicePermissionHandler((details) => {
    return details.deviceType === "bluetooth";
  });

  createWindow();

  app.on("activate", () => {
    if (BrowserWindow.getAllWindows().length === 0) {
      createWindow();
    }
  });
});

app.on("window-all-closed", () => {
  if (process.platform !== "darwin") {
    app.quit();
  }
});

ipcMain.on("select-bluetooth-device", (_event, deviceId) => {
  if (!bluetoothSelection) return;
  bluetoothSelection(deviceId);
  bluetoothSelection = null;
  if (mainWindow) {
    mainWindow.webContents.send("bluetooth-device-list", []);
  }
});

ipcMain.on("cancel-bluetooth-selection", () => {
  if (!bluetoothSelection) return;
  bluetoothSelection("");
  bluetoothSelection = null;
  if (mainWindow) {
    mainWindow.webContents.send("bluetooth-device-list", []);
  }
});

ipcMain.handle("play-native-prompt-tone", async () => {
  const tonePath = path.join(os.tmpdir(), "smart-home-prompt-tone.wav");
  fs.writeFileSync(tonePath, createPromptToneWav());
  await new Promise((resolve, reject) => {
    execFile("/usr/bin/afplay", [tonePath], (error) => {
      if (error) reject(error);
      else resolve();
    });
  });
  return true;
});

ipcMain.handle("get-system-bluetooth-devices", async () => {
  const [preferenceOutput, profilerOutput] = await Promise.all([
    execFileText("/usr/bin/defaults", ["read", "/Library/Preferences/com.apple.Bluetooth"]),
    execFileText("/usr/sbin/system_profiler", ["SPBluetoothDataType", "-json"])
  ]);
  return mergeBluetoothDevices([
    ...parseBluetoothPreference(preferenceOutput),
    ...parseSystemProfilerBluetooth(profilerOutput)
  ]);
});

ipcMain.handle("scan-nearby-bluetooth-devices", async () => {
  const scannerApp = path.join(__dirname, "native", "build", "BluetoothScanner.app");
  const outputPath = path.join(os.tmpdir(), `smart-home-bluetooth-scan-${Date.now()}.json`);
  await execFileText("/usr/bin/open", ["-Wn", scannerApp, "--args", outputPath], { timeout: 24000 });
  const scannerOutput = fs.existsSync(outputPath) ? fs.readFileSync(outputPath, "utf8") : "";
  if (fs.existsSync(outputPath)) fs.unlinkSync(outputPath);
  return mergeBluetoothDevices(parseScannerBluetooth(scannerOutput));
});

ipcMain.handle("connect-system-bluetooth-device", async (_event, address) => {
  const scannerApp = path.join(__dirname, "native", "build", "BluetoothScanner.app");
  const outputPath = path.join(os.tmpdir(), `smart-home-bluetooth-connect-${Date.now()}.json`);
  await execFileText("/usr/bin/open", ["-Wn", scannerApp, "--args", outputPath, "--connect", String(address || "")], { timeout: 16000 });
  const output = fs.existsSync(outputPath) ? fs.readFileSync(outputPath, "utf8") : "";
  if (fs.existsSync(outputPath)) fs.unlinkSync(outputPath);
  try {
    return JSON.parse(output || "{}");
  } catch (_error) {
    return { ok: false, error: "经典蓝牙连接没有返回有效结果。" };
  }
});

ipcMain.handle("get-bluetooth-power", async () => {
  const result = await runBluetoothHelper(["--power-state"], 8000);
  return Boolean(result.powered);
});

ipcMain.handle("set-bluetooth-power", async (_event, enabled) => {
  return runBluetoothHelper(["--power", enabled ? "on" : "off"], 10000);
});

ipcMain.handle("snap-window-half-screen", async () => {
  if (!mainWindow) return false;
  return applyWindowLayout(2);
});

async function runBluetoothHelper(args, timeout) {
  const scannerApp = path.join(__dirname, "native", "build", "BluetoothScanner.app");
  const outputPath = path.join(os.tmpdir(), `smart-home-bluetooth-helper-${Date.now()}.json`);
  await execFileText("/usr/bin/open", ["-Wn", scannerApp, "--args", outputPath, ...args], { timeout });
  const output = fs.existsSync(outputPath) ? fs.readFileSync(outputPath, "utf8") : "";
  if (fs.existsSync(outputPath)) fs.unlinkSync(outputPath);
  try {
    return JSON.parse(output || "{}");
  } catch (_error) {
    return { ok: false, error: "蓝牙操作没有返回有效结果。" };
  }
}

ipcMain.handle("apply-window-layout", async (_event, layout) => {
  if (!mainWindow) return false;
  return applyWindowLayout(layout);
});

ipcMain.handle("restore-window-layout", async () => {
  if (!mainWindow) return false;
  layoutWindowState = { layout: 1, index: -1 };
  if (mainWindow.isFullScreen()) mainWindow.setFullScreen(false);
  if (mainWindow.isMaximized()) mainWindow.unmaximize();
  mainWindow.setBounds(defaultWindowBounds || { width: 1180, height: 820 }, true);
  mainWindow.center();
  return true;
});

ipcMain.handle("trigger-system-split-view", async () => {
  if (!mainWindow) return { ok: false, error: "窗口还没有准备好。" };
  mainWindow.focus();
  return triggerSystemSplitView();
});

function applyWindowLayout(layout) {
  const size = normalizeWindowLayout(layout);
  const currentBounds = mainWindow.getBounds();
  const display = screen.getDisplayMatching(currentBounds);
  const workArea = display.workArea;

  if (size === 1) {
    layoutWindowState = { layout: 1, index: 0 };
    mainWindow.setBounds(workArea, true);
    return { layout: 1, index: 0 };
  }

  const dimensions = getLayoutDimensions(size);
  const nextIndex = layoutWindowState.layout === size
    ? (layoutWindowState.index + 1) % size
    : 0;
  const row = Math.floor(nextIndex / dimensions.columns);
  const column = nextIndex % dimensions.columns;
  const left = Math.round(workArea.x + (workArea.width * column) / dimensions.columns);
  const top = Math.round(workArea.y + (workArea.height * row) / dimensions.rows);
  const right = Math.round(workArea.x + (workArea.width * (column + 1)) / dimensions.columns);
  const bottom = Math.round(workArea.y + (workArea.height * (row + 1)) / dimensions.rows);

  layoutWindowState = { layout: size, index: nextIndex };
  mainWindow.setBounds({
    x: left,
    y: top,
    width: Math.max(1, right - left),
    height: Math.max(1, bottom - top)
  }, true);
  return { layout: size, index: nextIndex };
}

function normalizeWindowLayout(layout) {
  const size = Number(layout);
  return [1, 2, 4, 8, 16].includes(size) ? size : 2;
}

function getLayoutDimensions(layout) {
  if (layout === 2) return { columns: 2, rows: 1 };
  if (layout === 4) return { columns: 2, rows: 2 };
  if (layout === 8) return { columns: 4, rows: 2 };
  return { columns: 4, rows: 4 };
}

async function triggerSystemSplitView() {
  const scriptPath = path.join(os.tmpdir(), `smart-home-system-split-${Date.now()}.applescript`);
  fs.writeFileSync(scriptPath, createSystemSplitViewScript());
  const result = await execFileOutput("/usr/bin/osascript", [scriptPath], { timeout: 6000 });
  if (fs.existsSync(scriptPath)) fs.unlinkSync(scriptPath);
  const output = `${result.stdout}\n${result.stderr}`.trim();
  if (result.ok && /ok/.test(result.stdout)) return { ok: true };
  if (/不允许辅助访问|not allowed assistive access|not authorized/i.test(output)) {
    return { ok: false, error: "macOS 拒绝了辅助功能控制，无法从应用内触发系统分屏选项。" };
  }
  return { ok: false, error: output || "没有找到 macOS 的系统分屏菜单项。" };
}

function createSystemSplitViewScript() {
  return `
on clickNamedMenuItem(theMenu, candidates)
  tell application "System Events"
    repeat with menuItem in menu items of theMenu
      try
        set itemName to name of menuItem
        repeat with candidateName in candidates
          if itemName is candidateName then
            click menuItem
            return true
          end if
        end repeat
        if exists menu of menuItem then
          if my clickNamedMenuItem(menu of menuItem, candidates) then return true
        end if
      end try
    end repeat
  end tell
  return false
end clickNamedMenuItem

set processCandidates to {"Electron", "森居蓝牙管家", "smart-home-bluetooth-manager"}
set windowMenuCandidates to {"Window", "窗口"}
set splitCandidates to {"Tile Window to Left of Screen", "Tile Window to Right of Screen", "将窗口拼贴到屏幕左侧", "将窗口拼贴到屏幕右侧", "将窗口移到屏幕左侧", "将窗口移到屏幕右侧"}

tell application "System Events"
  repeat with processName in processCandidates
    if exists process processName then
      tell process processName
        set frontmost to true
        repeat with windowMenuName in windowMenuCandidates
          if exists menu bar item windowMenuName of menu bar 1 then
            click menu bar item windowMenuName of menu bar 1
            delay 0.15
            if my clickNamedMenuItem(menu of menu bar item windowMenuName of menu bar 1, splitCandidates) then
              return "ok"
            end if
          end if
        end repeat
      end tell
    end if
  end repeat
end tell

return "not-found"
`;
}

function execFileText(file, args, options = {}) {
  return new Promise((resolve) => {
    execFile(file, args, options, (error, stdout) => {
      resolve(error ? "" : stdout);
    });
  });
}

function execFileOutput(file, args, options = {}) {
  return new Promise((resolve) => {
    execFile(file, args, options, (error, stdout, stderr) => {
      resolve({
        ok: !error,
        stdout: stdout || "",
        stderr: stderr || "",
        code: error ? error.code : 0
      });
    });
  });
}

function mergeBluetoothDevices(devices) {
  const byKey = new Map();
  const byName = new Map();
  devices.forEach((device) => {
    if (!isKnownBluetoothName(device.name) || !device.address) return;
    const addressKey = device.address.toLowerCase();
    const nameKey = normalizeBluetoothName(device.name);
    const existing = byKey.get(addressKey) || byName.get(nameKey);
    const merged = mergeBluetoothDevice(existing, device);
    if (existing && existing.address && existing.address.toLowerCase() !== addressKey) {
      byKey.delete(existing.address.toLowerCase());
    }
    byKey.set(addressKey, merged);
    byName.set(nameKey, merged);
  });
  return Array.from(new Set(byKey.values()))
    .sort((a, b) => Number(b.paired) - Number(a.paired) || Number(b.lowEnergy) - Number(a.lowEnergy) || a.name.localeCompare(b.name));
}

function mergeBluetoothDevice(existing, next) {
  if (!existing) return next;
  const preferNextName = next.source === "ble-scan" || next.name.length > existing.name.length;
  return {
    ...existing,
    ...next,
    name: preferNextName ? next.name : existing.name,
    address: next.source === "ble-scan" ? next.address : existing.address,
    paired: existing.paired || next.paired,
    lowEnergy: existing.lowEnergy || next.lowEnergy,
    kind: existing.lowEnergy || next.lowEnergy ? "BLE" : (next.kind || existing.kind),
    battery: next.battery || existing.battery || ""
  };
}

function normalizeBluetoothName(name) {
  return String(name || "")
    .trim()
    .toLowerCase()
    .replace(/^le[-_\s]+/i, "")
    .replace(/\s+/g, " ");
}

function isKnownBluetoothName(name) {
  const normalized = name ? String(name).trim() : "";
  if (!normalized || /^(unknown|unknown device|unsupported|not supported|未命名蓝牙设备|未命名设备|不支持|n\/a|null|undefined)$/i.test(normalized)) {
    return false;
  }
  if (/^未知或不支持的设备/i.test(normalized)) return false;
  if (/\b[0-9a-f]{2}(?::[0-9a-f]{2}){5}\b/i.test(normalized)) return false;
  if (/[\\/]/.test(normalized)) return false;
  if (normalized.length <= 2) return false;
  if (/^u-wm[a-z0-9]+$/i.test(normalized)) return false;
  if (/^[a-z0-9]{22,}$/i.test(normalized)) return false;
  return true;
}

function parseBluetoothPreference(text) {
  const paired = new Set(readAddressList(text, "PairedDevices"));
  const lowEnergy = new Set(readAddressList(text, "LEPairedDevices"));
  const devices = [];
  const cacheStart = text.indexOf("DeviceCache =");
  const cacheEnd = text.indexOf("\n    HIDDevices =", cacheStart);
  if (cacheStart < 0 || cacheEnd < 0) return devices;
  const cacheText = text.slice(cacheStart, cacheEnd);

  const blockPattern = /"([0-9a-f]{2}(?:-[0-9a-f]{2}){5})" =\s+\{([\s\S]*?)\n        \};/gi;
  let match = blockPattern.exec(cacheText);
  while (match) {
    const address = match[1].toLowerCase();
    const body = match[2];
    const nameMatch = body.match(/\n\s+Name = ("[^"]+"|[^;\n]+);/) || body.match(/\n\s+displayName = ("[^"]+"|[^;\n]+);/);
    const name = nameMatch ? decodeBluetoothName(nameMatch[1]) : "";
    if (name) {
      devices.push({
        address,
        name,
        paired: paired.has(address),
        lowEnergy: lowEnergy.has(address) || /^LE-/i.test(name),
        kind: lowEnergy.has(address) || /^LE-/i.test(name) ? "BLE" : "Classic",
        battery: readPreferenceBattery(body)
      });
    }
    match = blockPattern.exec(cacheText);
  }

  return devices.sort((a, b) => Number(b.paired) - Number(a.paired) || a.name.localeCompare(b.name));
}

function parseSystemProfilerBluetooth(text) {
  if (!text.trim()) return [];
  try {
    const data = JSON.parse(text);
    const bluetoothItems = Array.isArray(data.SPBluetoothDataType) ? data.SPBluetoothDataType : [];
    return bluetoothItems.flatMap((item) => [
      ...readProfilerDeviceGroup(item.device_connected, true),
      ...readProfilerDeviceGroup(item.device_not_connected, false)
    ]);
  } catch (_error) {
    return [];
  }
}

function parseScannerBluetooth(text) {
  if (!text.trim()) return [];
  try {
    const devices = JSON.parse(text);
    return Array.isArray(devices) ? devices.map((device) => ({
      address: normalizeBluetoothAddress(device.address),
      name: String(device.name || "").trim(),
      paired: Boolean(device.paired),
      lowEnergy: Boolean(device.lowEnergy),
      kind: device.kind || "Classic",
      source: device.source || "inquiry",
      battery: normalizeBatteryValue(device.battery)
    })) : [];
  } catch (_error) {
    return [];
  }
}

function readProfilerDeviceGroup(group, connected) {
  if (!Array.isArray(group)) return [];
  return group.flatMap((entry) => Object.entries(entry).map(([name, details]) => {
    const services = typeof details.device_services === "string" ? details.device_services : "";
    const lowEnergy = /\b(BLE|GATT|LEA)\b/i.test(services);
    return {
      address: normalizeBluetoothAddress(details.device_address || name),
      name,
      paired: connected,
      lowEnergy,
      kind: lowEnergy ? "BLE" : "Classic",
      rssi: details.device_rssi || "",
      battery: readProfilerBattery(details)
    };
  }));
}

function readPreferenceBattery(body) {
  const match = body.match(/\n\s+(?:BatteryPercent|BatteryPercentage|BatteryLevel|Battery|batteryPercent|batteryLevel|battery)\s+=\s+("?[^";\n]+"?);/);
  return match ? normalizeBatteryValue(match[1]) : "";
}

function readProfilerBattery(details) {
  const keys = [
    "device_batteryPercent",
    "device_batteryPercentage",
    "device_batteryLevel",
    "device_battery",
    "batteryPercent",
    "batteryPercentage",
    "batteryLevel",
    "battery"
  ];
  for (const key of keys) {
    const value = normalizeBatteryValue(details[key]);
    if (value) return value;
  }
  return "";
}

function normalizeBatteryValue(value) {
  if (value === undefined || value === null || value === "") return "";
  if (typeof value === "number" && Number.isFinite(value)) {
    const normalized = value <= 1 ? Math.round(value * 100) : Math.round(value);
    return `${Math.max(0, Math.min(100, normalized))}%`;
  }
  const text = String(value).trim().replace(/^"|"$/g, "");
  const match = text.match(/(\d+(?:\.\d+)?)/);
  if (!match) return "";
  const raw = Number(match[1]);
  if (!Number.isFinite(raw)) return "";
  const normalized = raw <= 1 ? Math.round(raw * 100) : Math.round(raw);
  return `${Math.max(0, Math.min(100, normalized))}%`;
}

function readAddressList(text, key) {
  const match = text.match(new RegExp(`${key} =\\s+\\(([\\s\\S]*?)\\);`));
  if (!match) return [];
  return Array.from(match[1].matchAll(/"([0-9a-f]{2}(?:-[0-9a-f]{2}){5})"/gi), (item) => item[1].toLowerCase());
}

function decodeBluetoothName(value) {
  const trimmed = value.trim();
  if (!trimmed.startsWith('"')) return trimmed;
  return trimmed.slice(1, -1).replace(/\\U([0-9a-fA-F]{4})/g, (_match, hex) => String.fromCharCode(parseInt(hex, 16)));
}

function normalizeBluetoothAddress(value) {
  return String(value || "").trim().replace(/:/g, "-").toLowerCase();
}

function createPromptToneWav() {
  const sampleRate = 44100;
  const durationSeconds = 1.24;
  const sampleCount = Math.floor(sampleRate * durationSeconds);
  const dataSize = sampleCount * 2;
  const buffer = Buffer.alloc(44 + dataSize);

  buffer.write("RIFF", 0);
  buffer.writeUInt32LE(36 + dataSize, 4);
  buffer.write("WAVE", 8);
  buffer.write("fmt ", 12);
  buffer.writeUInt32LE(16, 16);
  buffer.writeUInt16LE(1, 20);
  buffer.writeUInt16LE(1, 22);
  buffer.writeUInt32LE(sampleRate, 24);
  buffer.writeUInt32LE(sampleRate * 2, 28);
  buffer.writeUInt16LE(2, 32);
  buffer.writeUInt16LE(16, 34);
  buffer.write("data", 36);
  buffer.writeUInt32LE(dataSize, 40);

  for (let i = 0; i < sampleCount; i += 1) {
    const time = i / sampleRate;
    const sample = (
      chimeSample(time, 392, 0, 0.48, 0.42, 1.018) +
      chimeSample(time, 493.88, 0.05, 0.54, 0.5, 1.012) +
      chimeSample(time, 659.25, 0.1, 0.58, 0.42, 1.006) +
      chimeSample(time, 783.99, 0.16, 0.48, 0.28, 1.002) +
      chimeSample(time, 659.25, 0.66, 0.4, 0.34, 0.992) +
      chimeSample(time, 493.88, 0.72, 0.42, 0.38, 0.986) +
      chimeSample(time, 392, 0.8, 0.36, 0.3, 0.98)
    ) * 0.12;
    buffer.writeInt16LE(Math.max(-1, Math.min(1, sample)) * 32767, 44 + i * 2);
  }

  return buffer;
}

function chimeSample(time, frequency, delay, duration, volume, endRatio) {
  const t = time - delay;
  if (t < 0 || t > duration) return 0;
  const attack = Math.min(1, t / 0.055);
  const release = Math.max(0, 1 - t / duration);
  const envelope = attack * release * release * volume;
  const drift = frequency * (1 + (endRatio - 1) * (t / duration));
  return Math.sin(2 * Math.PI * drift * t) * envelope;
}
