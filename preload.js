"use strict";

const { contextBridge, ipcRenderer } = require("electron");

contextBridge.exposeInMainWorld("smartHomeBridge", {
  onBluetoothDevices(callback) {
    ipcRenderer.on("bluetooth-device-list", (_event, devices) => callback(devices));
  },
  onWindowLayoutChanging(callback) {
    ipcRenderer.on("window-layout-changing", callback);
  },
  selectBluetoothDevice(deviceId) {
    ipcRenderer.send("select-bluetooth-device", deviceId);
  },
  cancelBluetoothSelection() {
    ipcRenderer.send("cancel-bluetooth-selection");
  },
  playNativePromptTone() {
    return ipcRenderer.invoke("play-native-prompt-tone");
  },
  getSystemBluetoothDevices() {
    return ipcRenderer.invoke("get-system-bluetooth-devices");
  },
  scanNearbyBluetoothDevices() {
    return ipcRenderer.invoke("scan-nearby-bluetooth-devices");
  },
  connectSystemBluetoothDevice(address) {
    return ipcRenderer.invoke("connect-system-bluetooth-device", address);
  },
  getBluetoothPower() {
    return ipcRenderer.invoke("get-bluetooth-power");
  },
  setBluetoothPower(enabled) {
    return ipcRenderer.invoke("set-bluetooth-power", enabled);
  },
  snapWindowHalfScreen() {
    return ipcRenderer.invoke("snap-window-half-screen");
  },
  applyWindowLayout(layout) {
    return ipcRenderer.invoke("apply-window-layout", layout);
  },
  restoreWindowLayout() {
    return ipcRenderer.invoke("restore-window-layout");
  },
  triggerSystemSplitView() {
    return ipcRenderer.invoke("trigger-system-split-view");
  }
});

window.addEventListener("DOMContentLoaded", () => {
  document.body.dataset.runtime = "electron";
});
