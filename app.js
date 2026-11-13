"use strict";

const devices = [];
const iconPaths = {
  filter: '<path d="M5 4h14v3l-5 6v5l-4 2v-7L5 7V4Z"/>',
  pot: '<path d="M6 9h12v8a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3V9Z"/><path d="M9 6h6M4 11H2M22 11h-2"/>',
  router: '<path d="M4 15h16v5H4z"/><path d="M7 15V9M12 15V6M17 15V9"/>',
  remote: '<rect x="8" y="3" width="8" height="18" rx="2"/><path d="M10 7h4M10 11h4"/>',
  gateway: '<path d="M4 14h16v6H4z"/><path d="M7 14V5M11 14V5M15 14V5M19 14V5"/>',
  lock: '<rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
  lamp: '<path d="M8 4h8l2 7H6l2-7Z"/><path d="M12 11v8M9 20h6"/>'
};

const CONNECT_RETRY_LIMIT = 3;
const CONNECT_RETRY_DELAY_MS = 900;

let activeRoom = "all";
let selectedId = "";
let selectedBluetoothDevice = null;
let selectedGattServer = null;
let selectedServices = [];
let systemBluetoothDevices = [];
let hasScannedNearby = false;
const grid = document.querySelector("#deviceGrid");
const detail = document.querySelector("#detailCard");
const nearbyList = document.querySelector("#nearbyList");
const deviceModal = document.querySelector("#deviceModal");
const deviceModalTitle = document.querySelector("#deviceModalTitle");
const deviceModalEyebrow = document.querySelector("#deviceModalEyebrow");
const deviceModalText = document.querySelector("#deviceModalText");
const modalDeviceList = document.querySelector("#modalDeviceList");
const bluetoothStatusButton = document.querySelector("#bluetoothStatusButton");
const bluetoothStatusText = document.querySelector("#bluetoothStatusText");
const bluetoothMenu = document.querySelector("#bluetoothMenu");
const bluetoothMenuList = document.querySelector("#bluetoothMenuList");
const bluetoothMenuScanButton = document.querySelector("#bluetoothMenuScanButton");
const bluetoothPowerButton = document.querySelector("#bluetoothPowerButton");
const bluetoothDiscoveredList = document.querySelector("#bluetoothDiscoveredList");
const layoutButton = document.querySelector("#layoutButton");
const layoutMenu = document.querySelector("#layoutMenu");

function renderDevices() {
  const filtered = devices.filter((device) => {
    return isSupportedDevice(device) && (activeRoom === "all" || device.roomId === activeRoom);
  });
  if (!filtered.length) {
    grid.innerHTML = `<section class="empty-state"><h2>还没有真实设备</h2><p>点击右上角添加按钮扫描附近可识别的蓝牙设备。</p></section>`;
    return;
  }

  grid.innerHTML = filtered.map((device) => {
    const selected = device.id === selectedId ? " selected" : "";
    const offline = device.offline ? " offline" : "";
    const metaPrefix = device.warning ? `<span class="warning">${device.warning}</span> | ` : "";
    return `<button class="device-card${selected}${offline}" type="button" data-id="${device.id}" aria-label="${device.name}"><span class="badge">${device.status}</span><div class="device-icon"><svg viewBox="0 0 24 24" aria-hidden="true">${iconPaths[device.icon]}</svg></div><h3>${device.name}</h3><p>${device.room} | ${metaPrefix}${device.meta}</p></button>`;
  }).join("");
  document.querySelectorAll(".device-card").forEach((card) => {
    card.addEventListener("click", () => selectDevice(card.dataset.id));
  });
}

function renderDetail() {
  const device = devices.find((item) => item.id === selectedId);
  if (!device || !isSupportedDevice(device)) {
    detail.innerHTML = `<p class="eyebrow">Device Detail</p><h2>等待连接</h2><p class="notice">当前没有接入设备。请先扫描曾连接过的蓝牙设备，或点击右上角添加新设备。</p><button class="primary-button" type="button" id="detailScanButton">扫描曾连接设备</button>`;
    document.querySelector("#detailScanButton").addEventListener("click", () => scan("known"));
    return;
  }

  const connectButtonText = device.systemKind === "Classic"
    ? (device.connected ? "重新连接蓝牙" : "连接蓝牙")
    : (device.connected ? "重新连接" : "连接蓝牙服务");

  detail.innerHTML = `
    <p class="eyebrow">Device Detail</p>
    <h2>${device.name}</h2>
    <dl>
      <div><dt>房间</dt><dd>${device.room}</dd></div>
      <div><dt>连接</dt><dd>${device.status}</dd></div>
      <div><dt>信号</dt><dd>${device.signal}</dd></div>
      <div><dt>电量</dt><dd>${device.battery}</dd></div>
      <div><dt>服务</dt><dd>${device.services || "未读取"}</dd></div>
      <div><dt>信息</dt><dd>${device.meta}</dd></div>
    </dl>
    <div class="action-row">
      <button class="primary-button" type="button" id="connectButton">${connectButtonText}</button>
      <button class="text-button wide" type="button" id="toneButton">提示音</button>
      <button class="text-button wide" type="button" id="forgetButton">移除</button>
    </div>
    <form class="wifi-form" id="wifiForm">
      <p class="notice">无线网络配网需要设备厂商提供蓝牙服务标识和写入特征标识。填入后会把网络名称和密码写入设备。</p>
      <label>无线网络名称<input name="ssid" autocomplete="off" placeholder="家里的无线网络名称" /></label>
      <label>无线网络密码<input name="password" type="password" autocomplete="off" placeholder="无线网络密码" /></label>
      <label>蓝牙服务标识<input name="serviceUuid" autocomplete="off" placeholder="例如 0000xxxx-0000-1000-8000-00805f9b34fb" /></label>
      <label>写入特征标识<input name="characteristicUuid" autocomplete="off" placeholder="厂商提供的写入特征标识" /></label>
      <button class="primary-button" type="submit">写入无线网络配网</button>
    </form>
  `;

  document.querySelector("#connectButton").addEventListener("click", connectSelectedDevice);
  document.querySelector("#toneButton").addEventListener("click", playPromptTone);
  document.querySelector("#forgetButton").addEventListener("click", forgetSelectedDevice);
  document.querySelector("#wifiForm").addEventListener("submit", provisionWifi);
}

function renderNearby(devicesFromBluetooth = [], scanning = false) {
  const supportedBluetoothDevices = devicesFromBluetooth.filter(isDisplayableBluetoothDevice);
  if (scanning) {
    nearbyList.innerHTML = `<li><span>正在扫描可识别蓝牙设备...</span><small>应用内</small></li>${renderSystemDeviceRows()}`;
    return;
  }

  const bleRows = supportedBluetoothDevices.length ? supportedBluetoothDevices.map((device) => `
    <li>
      <button class="nearby-device ble-device" type="button" data-id="${device.deviceId}">
        <span>${device.deviceName}</span>
        <small>蓝牙</small>
      </button>
    </li>
  `).join("") : "";
  const emptyRows = !bleRows && !systemBluetoothDevices.length && hasScannedNearby ? `<li><span>未发现可识别蓝牙设备</span><small>应用内</small></li>` : "";

  nearbyList.innerHTML = `${bleRows}${renderSystemDeviceRows()}${emptyRows}`;

  document.querySelectorAll(".ble-device").forEach((button) => {
    button.addEventListener("click", () => {
      window.smartHomeBridge.selectBluetoothDevice(button.dataset.id);
    });
  });

  bindSystemDeviceButtons();
}

function renderSystemDeviceRows() {
  if (!systemBluetoothDevices.length) return "";
  return `
    <li class="nearby-section">系统蓝牙设备</li>
    ${systemBluetoothDevices.map((device) => `
      <li>
        <button class="nearby-device system-device" type="button" data-address="${device.address}">
          <span>${device.name}</span>
          <small>${formatBluetoothListStatus(device)}</small>
        </button>
      </li>
    `).join("")}
  `;
}

function renderBluetoothMenuDevices(devicesForMenu) {
  if (!devicesForMenu.length) {
    bluetoothMenuList.innerHTML = `<li><span class="bluetooth-device-dot">?</span><span class="bluetooth-device-main"><span>暂无曾连接设备</span><small>扫描后显示</small></span></li>`;
    return;
  }
  bluetoothMenuList.innerHTML = devicesForMenu.map((device) => `
    <li>
      <button class="bluetooth-menu-device system-device" type="button" data-address="${device.address}">
        <span class="bluetooth-device-dot">${deviceIconLabel(device.name)}</span>
        <span class="bluetooth-device-main">
          <span>${device.name}</span>
          <small>${device.paired ? "已配对" : "未连接"}</small>
        </span>
      </button>
    </li>
  `).join("");
  bindSystemDeviceButtons(bluetoothMenuList, { closeMenu: true });
}

function renderBluetoothMenuDiscovered(devicesForMenu, scanning = false) {
  if (scanning) {
    bluetoothDiscoveredList.innerHTML = `<li><span class="bluetooth-device-dot">…</span><span class="bluetooth-device-main"><span>正在扫描</span><small>应用内</small></span></li>`;
    return;
  }

  const visibleDevices = devicesForMenu.filter((device) => isKnownDeviceName(device.name));
  if (!visibleDevices.length) {
    bluetoothDiscoveredList.innerHTML = `<li><span class="bluetooth-device-dot">?</span><span class="bluetooth-device-main"><span>暂无发现设备</span><small>扫描后显示</small></span></li>`;
    return;
  }

  bluetoothDiscoveredList.innerHTML = visibleDevices.map((device) => `
    <li>
      <button class="bluetooth-menu-device system-device" type="button" data-address="${device.address}">
        <span class="bluetooth-device-dot">${deviceIconLabel(device.name)}</span>
        <span class="bluetooth-device-main">
          <span>${device.name}</span>
          <small>${formatBluetoothListStatus(device)}</small>
        </span>
      </button>
    </li>
  `).join("");
  bindSystemDeviceButtons(bluetoothDiscoveredList, { closeMenu: true });
}

function deviceIconLabel(name) {
  if (/keyboard|keychron|键盘/i.test(name)) return "⌨";
  if (/mouse|lift|鼠标/i.test(name)) return "●";
  return "●";
}

function formatBluetoothListStatus(device) {
  return device.paired ? "已配对" : "蓝牙";
}

function formatBluetoothKind(_kind) {
  return "蓝牙";
}

function isKnownDeviceName(name) {
  const normalized = name ? name.trim() : "";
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

function normalizeDeviceName(name) {
  return String(name || "")
    .trim()
    .toLowerCase()
    .replace(/^le[-_\s]+/i, "")
    .replace(/[-_\s]+/g, " ")
    .replace(/\b(series|soundlink)\b/g, "")
    .replace(/\s+/g, " ");
}

function deviceNameTokens(name) {
  return normalizeDeviceName(name)
    .split(/\s+/)
    .map((token) => token.trim())
    .filter((token) => token.length >= 3);
}

function isDisplayableBluetoothDevice(device) {
  return isKnownDeviceName(device.deviceName);
}

function isSupportedDevice(device) {
  return isKnownDeviceName(device.name);
}

function selectDevice(id) {
  selectedId = id;
  renderDevices();
  renderDetail();
}

async function scan(mode = "known") {
  hasScannedNearby = true;
  renderNearby([], true);
  openDeviceModal(true, mode);
  const knownDevices = await loadSystemBluetoothDevices();
  if (mode === "new" && window.smartHomeBridge && window.smartHomeBridge.scanNearbyBluetoothDevices) {
    const nearbyDevices = await window.smartHomeBridge.scanNearbyBluetoothDevices();
    systemBluetoothDevices = nearbyDevices
      .filter((device) => isKnownDeviceName(device.name))
      .filter((device) => !matchesKnownDevice(device, knownDevices));
  } else {
    systemBluetoothDevices = knownDevices;
  }
  renderNearby([], false);
  openDeviceModal(false, mode);
  detail.innerHTML = mode === "new"
    ? `<p class="eyebrow">Bluetooth</p><h2>添加设备</h2><p class="notice">已搜索从未连接过的附近设备，结果显示在添加面板中。</p>`
    : `<p class="eyebrow">Bluetooth</p><h2>扫描完成</h2><p class="notice">已显示以前连接过至少一次的蓝牙设备。</p>`;
}

function openAddDeviceModal() {
  activeRoom = "unassigned";
  document.querySelectorAll(".tab").forEach((item) => item.classList.toggle("active", item.dataset.room === activeRoom));
  selectedId = devices[0] ? devices[0].id : "";
  renderDevices();
  renderDetail();
  scan("new");
}

function openDeviceModal(scanning = false, mode = "known") {
  deviceModalTitle.textContent = mode === "new" ? "添加设备" : "扫描设备";
  deviceModalEyebrow.textContent = "Bluetooth Scan";
  deviceModalText.textContent = scanning
    ? (mode === "new" ? "正在搜索从未连接过的附近蓝牙设备。" : "正在读取以前连接过的蓝牙设备。")
    : (mode === "new" ? "这里显示从未连接过的附近设备。" : "这里显示以前连接过至少一次的设备。");
  modalDeviceList.innerHTML = renderModalDeviceRows(scanning);
  bindBluetoothDeviceButtons(modalDeviceList);
  bindSystemDeviceButtons(modalDeviceList);
  deviceModal.classList.add("open");
  deviceModal.setAttribute("aria-hidden", "false");
}

function closeDeviceModal(cancelSelection = true) {
  if (cancelSelection && window.smartHomeBridge) {
    window.smartHomeBridge.cancelBluetoothSelection();
  }
  deviceModal.classList.remove("open");
  deviceModal.setAttribute("aria-hidden", "true");
}

async function toggleBluetoothMenu() {
  if (bluetoothMenu.classList.contains("open")) {
    closeBluetoothMenu();
    return;
  }
  bluetoothMenu.classList.add("open");
  bluetoothMenu.setAttribute("aria-hidden", "false");
  bluetoothStatusButton.setAttribute("aria-expanded", "true");
  bluetoothMenuList.innerHTML = `<li><span class="bluetooth-device-dot">…</span><span class="bluetooth-device-main"><span>正在读取设备</span><small>应用内</small></span></li>`;
  renderBluetoothMenuDiscovered([], false);
  refreshBluetoothPowerButton();
  const knownDevices = await loadSystemBluetoothDevices();
  mergeSystemBluetoothDevices(knownDevices);
  renderBluetoothMenuDevices(knownDevices);
}

function closeBluetoothMenu() {
  bluetoothMenu.classList.remove("open");
  bluetoothMenu.setAttribute("aria-hidden", "true");
  bluetoothStatusButton.setAttribute("aria-expanded", "false");
}

function toggleLayoutMenu() {
  const willOpen = !layoutMenu.classList.contains("open");
  layoutMenu.classList.toggle("open", willOpen);
  layoutMenu.setAttribute("aria-hidden", String(!willOpen));
  layoutButton.setAttribute("aria-expanded", String(willOpen));
}

function closeLayoutMenu() {
  layoutMenu.classList.remove("open");
  layoutMenu.setAttribute("aria-hidden", "true");
  layoutButton.setAttribute("aria-expanded", "false");
}

function closeFloatingSurfaces() {
  closeBluetoothMenu();
  closeLayoutMenu();
}

function applyWindowLayout(layout) {
  if (!window.smartHomeBridge || !window.smartHomeBridge.applyWindowLayout) return;
  closeFloatingSurfaces();
  window.smartHomeBridge.applyWindowLayout(Number(layout));
}

function restoreWindowLayout() {
  if (!window.smartHomeBridge || !window.smartHomeBridge.restoreWindowLayout) return;
  closeFloatingSurfaces();
  window.smartHomeBridge.restoreWindowLayout();
}

async function triggerSystemSplitView() {
  if (!window.smartHomeBridge || !window.smartHomeBridge.triggerSystemSplitView) return;
  closeFloatingSurfaces();
  const result = await window.smartHomeBridge.triggerSystemSplitView();
  if (!result || !result.ok) {
    showDetailError("无法打开系统分屏", result && result.error ? result.error : "macOS 没有接受系统分屏请求。");
  }
}

function renderModalDeviceRows(scanning = false, devicesFromBluetooth = []) {
  const supportedBluetoothDevices = devicesFromBluetooth.filter(isDisplayableBluetoothDevice);
  const usedNames = new Set();
  const bluetoothRows = supportedBluetoothDevices.map((device) => `
    <li>
      <button class="nearby-device ble-device" type="button" data-id="${device.deviceId}">
        <span>${device.deviceName}</span>
        <small>附近</small>
      </button>
    </li>
  `).join("");
  supportedBluetoothDevices.forEach((device) => usedNames.add(normalizeDeviceName(device.deviceName)));
  const systemRows = systemBluetoothDevices.filter((device) => {
    const nameKey = normalizeDeviceName(device.name);
    if (usedNames.has(nameKey)) return false;
    usedNames.add(nameKey);
    return true;
  }).map((device) => `
    <li>
      <button class="nearby-device system-device" type="button" data-address="${device.address}">
        <span>${device.name}</span>
        <small>${formatBluetoothListStatus(device)}</small>
      </button>
    </li>
  `).join("");

  if (bluetoothRows || systemRows) {
    return `${bluetoothRows}${systemRows}`;
  }
  if (scanning) return `<li><span>正在扫描...</span><small>应用内</small></li>`;
  return `<li><span>未发现可识别蓝牙设备</span><small>应用内</small></li>`;
}

function bindBluetoothDeviceButtons(root = document) {
  root.querySelectorAll(".ble-device").forEach((button) => {
    button.addEventListener("click", () => {
      window.smartHomeBridge.selectBluetoothDevice(button.dataset.id);
    });
  });
}

function bindSystemDeviceButtons(root = document, options = {}) {
  root.querySelectorAll(".system-device").forEach((button) => {
    button.addEventListener("click", () => {
      selectSystemBluetoothDevice(button.dataset.address);
      closeDeviceModal();
      if (options.closeMenu) closeBluetoothMenu();
    });
  });
}

async function refreshBluetoothPowerButton() {
  if (!window.smartHomeBridge || !window.smartHomeBridge.getBluetoothPower) return;
  try {
    const powered = await window.smartHomeBridge.getBluetoothPower();
    setBluetoothPowerState(powered);
  } catch (_error) {
    bluetoothPowerButton.classList.remove("off");
  }
}

function setBluetoothPowerState(powered) {
  bluetoothPowerButton.classList.toggle("off", !powered);
  bluetoothPowerButton.setAttribute("aria-pressed", String(powered));
  bluetoothStatusText.textContent = powered ? "蓝牙已开启" : "蓝牙已关闭";
  document.body.classList.toggle("bluetooth-off", !powered);
}

async function toggleBluetoothPower() {
  if (!window.smartHomeBridge || !window.smartHomeBridge.setBluetoothPower) return;
  const nextPowered = bluetoothPowerButton.getAttribute("aria-pressed") !== "true";
  bluetoothPowerButton.disabled = true;
  try {
    const result = await window.smartHomeBridge.setBluetoothPower(nextPowered);
    const powered = Boolean(result && result.powered);
    setBluetoothPowerState(powered);
    if (powered) {
      const knownDevices = await loadSystemBluetoothDevices();
      mergeSystemBluetoothDevices(knownDevices);
      renderBluetoothMenuDevices(knownDevices);
    } else {
      bluetoothMenuList.innerHTML = `<li><span class="bluetooth-device-dot">!</span><span class="bluetooth-device-main"><span>蓝牙已关闭</span><small>点击开关开启</small></span></li>`;
      renderBluetoothMenuDiscovered([], false);
    }
  } finally {
    bluetoothPowerButton.disabled = false;
  }
}

async function refreshSystemBluetoothDevices() {
  try {
    systemBluetoothDevices = await loadSystemBluetoothDevices();
  } catch (error) {
    console.warn("System Bluetooth device lookup failed:", error);
    systemBluetoothDevices = [];
  }
}

async function loadSystemBluetoothDevices() {
  if (!window.smartHomeBridge || !window.smartHomeBridge.getSystemBluetoothDevices) return [];
  const allDevices = await window.smartHomeBridge.getSystemBluetoothDevices();
  return allDevices.filter((device) => isKnownDeviceName(device.name));
}

function matchesKnownDevice(device, knownDevices) {
  const address = String(device.address || "").toLowerCase();
  const name = normalizeDeviceName(device.name);
  const tokens = deviceNameTokens(device.name);
  return knownDevices.some((known) => {
    const knownName = normalizeDeviceName(known.name);
    const knownTokens = deviceNameTokens(known.name);
    if (String(known.address || "").toLowerCase() === address || knownName === name) return true;
    if (!tokens.length || !knownTokens.length) return false;
    return tokens.some((token) => knownTokens.includes(token));
  });
}

function mergeSystemBluetoothDevices(nextDevices) {
  const byAddress = new Map(systemBluetoothDevices.map((device) => [device.address, device]));
  const byName = new Map(systemBluetoothDevices.map((device) => [normalizeDeviceName(device.name), device]));
  nextDevices.filter((device) => isKnownDeviceName(device.name)).forEach((device) => {
    const existing = byAddress.get(device.address) || byName.get(normalizeDeviceName(device.name));
    const merged = mergeDeviceEntry(existing, device);
    if (existing && existing.address !== merged.address) {
      byAddress.delete(existing.address);
    }
    byAddress.set(merged.address, merged);
    byName.set(normalizeDeviceName(merged.name), merged);
  });
  systemBluetoothDevices = Array.from(new Set(byAddress.values()));
}

function mergeDeviceEntry(existing, next) {
  if (!existing) return next;
  const preferNextName = next.source === "ble-scan" || next.name.length > existing.name.length;
  return {
    ...existing,
    ...next,
    name: preferNextName ? next.name : existing.name,
    address: next.source === "ble-scan" ? next.address : existing.address,
    paired: existing.paired || next.paired,
    lowEnergy: existing.lowEnergy || next.lowEnergy,
    kind: existing.lowEnergy || next.lowEnergy ? "BLE" : (next.kind || existing.kind)
  };
}

function selectSystemBluetoothDevice(address) {
  const systemDevice = systemBluetoothDevices.find((device) => device.address === address);
  if (!systemDevice) return;
  selectedBluetoothDevice = null;
  selectedGattServer = null;
  selectedServices = [];
  const fakeDevice = {
    id: `system-${systemDevice.address}`,
    name: systemDevice.name,
    room: "未分配",
    roomId: "unassigned",
    status: systemDevice.paired ? "已配对" : "蓝牙",
    meta: "蓝牙系统设备",
    signal: formatBluetoothKind(systemDevice.kind),
    battery: "系统读取",
    icon: "gateway",
    warning: systemDevice.paired ? "已配对" : "蓝牙",
    connected: false,
    services: systemDevice.paired ? "系统蓝牙" : "未配对",
    systemAddress: systemDevice.address,
    systemKind: systemDevice.kind
  };
  const existing = devices.find((item) => item.id === fakeDevice.id);
  if (existing) Object.assign(existing, fakeDevice);
  else devices.unshift(fakeDevice);
  selectedId = fakeDevice.id;
  renderDevices();
  renderDetail();
}

async function connectSelectedDevice() {
  if (!selectedBluetoothDevice || !selectedBluetoothDevice.gatt) {
    const device = devices.find((item) => item.id === selectedId);
    if (device && device.systemKind === "Classic") {
      await connectSystemBluetoothDevice(device);
      return;
    }
    showDetailError("还没有选择蓝牙设备", "请先扫描并选择一个蓝牙设备。");
    return;
  }

  const device = devices.find((item) => item.id === selectedId);
  if (device) {
    device.status = "连接中";
    device.meta = "准备重试蓝牙服务";
    renderDevices();
    renderDetail();
  }

  for (let attempt = 1; attempt <= CONNECT_RETRY_LIMIT; attempt += 1) {
    try {
      updateSelectedDevice({
        status: "连接中",
        meta: `正在建立蓝牙服务连接，第 ${attempt}/${CONNECT_RETRY_LIMIT} 次`
      });

      if (selectedBluetoothDevice.gatt.connected) {
        selectedBluetoothDevice.gatt.disconnect();
        await sleep(250);
      }

      selectedGattServer = await selectedBluetoothDevice.gatt.connect();
      selectedServices = await readAllowedServices(selectedGattServer);
      const battery = await readBatteryLevel(selectedGattServer);
      upsertBluetoothDevice(selectedBluetoothDevice, true, {
        battery: battery === null ? "未提供" : `${battery}%`,
        services: selectedServices === null ? "权限受限" : `${selectedServices.length} 个`,
        meta: selectedServices === null ? "蓝牙服务已连接，服务读取受限" : "蓝牙服务已连接"
      });
      await playPromptTone();
      return;
    } catch (error) {
      const finalAttempt = attempt === CONNECT_RETRY_LIMIT;
      if (!finalAttempt) {
        updateSelectedDevice({
          status: "重试中",
          meta: `第 ${attempt} 次失败，正在重试`
        });
        await sleep(CONNECT_RETRY_DELAY_MS);
        continue;
      }

      upsertBluetoothDevice(selectedBluetoothDevice, false, {
        status: "连接失败",
        meta: formatBluetoothError(selectedBluetoothDevice, error)
      });
    }
  }
}

async function connectSystemBluetoothDevice(device) {
  if (!device || !device.systemAddress || !window.smartHomeBridge || !window.smartHomeBridge.connectSystemBluetoothDevice) {
    showDetailError("无法连接经典蓝牙", "应用内经典蓝牙连接接口不可用。");
    return;
  }

  updateSelectedDevice({
    status: "连接中",
    meta: "正在通过应用内蓝牙连接",
    warning: "蓝牙"
  });

  const result = await window.smartHomeBridge.connectSystemBluetoothDevice(device.systemAddress);
  if (result && result.ok) {
    updateSelectedDevice({
      status: "已连接",
      meta: "应用内经典蓝牙已连接",
      warning: "已配对",
      connected: true,
      services: "经典蓝牙",
      signal: "蓝牙"
    });
    await playPromptTone();
    return;
  }

  updateSelectedDevice({
    status: "连接失败",
    meta: result && result.error ? result.error : "经典蓝牙连接失败",
    connected: false
  });
}

async function readAllowedServices(server) {
  try {
    return await server.getPrimaryServices();
  } catch (_error) {
    return null;
  }
}

async function readBatteryLevel(server) {
  try {
    const service = await server.getPrimaryService("battery_service");
    const characteristic = await service.getCharacteristic("battery_level");
    const value = await characteristic.readValue();
    return value.getUint8(0);
  } catch (_error) {
    return null;
  }
}

function updateSelectedDevice(patch) {
  const device = devices.find((item) => item.id === selectedId);
  if (!device) return;
  Object.assign(device, patch);
  renderDevices();
  renderDetail();
}

function upsertBluetoothDevice(bluetoothDevice, connected, overrides = {}) {
  const id = bluetoothDevice.id;
  const existing = devices.find((item) => item.id === id);
  const next = {
    id,
    name: bluetoothDevice.name || "未命名蓝牙设备",
    room: "未分配",
    roomId: "unassigned",
    status: connected ? "已连接" : "已发现",
    meta: connected ? "蓝牙服务已连接" : "等待连接",
    signal: "蓝牙",
    battery: "未读取",
    icon: "gateway",
    warning: "真实设备",
    connected,
    services: "未读取",
    ...overrides
  };

  if (existing) {
    Object.assign(existing, next);
  } else {
    devices.unshift(next);
  }

  selectedId = id;
  renderDevices();
  renderDetail();
}

function sleep(ms) {
  return new Promise((resolve) => window.setTimeout(resolve, ms));
}

function formatBluetoothError(bluetoothDevice, error) {
  const message = error && error.message ? error.message : "未知蓝牙错误";
  const name = bluetoothDevice.name || "";
  if (/bose|soundlink|revolve/i.test(name)) {
    return `重试 ${CONNECT_RETRY_LIMIT} 次失败：${message}。这个设备大概率是经典蓝牙音频设备，不开放蓝牙服务控制，请在扫描结果里选择系统蓝牙设备后用应用内经典蓝牙连接。`;
  }
  return `重试 ${CONNECT_RETRY_LIMIT} 次失败：${message}`;
}

async function playPromptTone() {
  const AudioContext = window.AudioContext || window.webkitAudioContext;
  if (AudioContext) {
    const audioContext = new AudioContext();
    if (audioContext.state === "suspended") {
      await audioContext.resume();
    }

    const master = audioContext.createGain();
    master.gain.setValueAtTime(0.0001, audioContext.currentTime);
    master.gain.exponentialRampToValueAtTime(0.12, audioContext.currentTime + 0.05);
    master.gain.exponentialRampToValueAtTime(0.07, audioContext.currentTime + 0.76);
    master.gain.exponentialRampToValueAtTime(0.0001, audioContext.currentTime + 1.18);
    master.connect(audioContext.destination);

    playChimeNote(audioContext, master, 392, 0, 0.48, 0.42, 1.018);
    playChimeNote(audioContext, master, 493.88, 0.05, 0.54, 0.5, 1.012);
    playChimeNote(audioContext, master, 659.25, 0.1, 0.58, 0.42, 1.006);
    playChimeNote(audioContext, master, 783.99, 0.16, 0.48, 0.28, 1.002);
    playChimeNote(audioContext, master, 659.25, 0.66, 0.4, 0.34, 0.992);
    playChimeNote(audioContext, master, 493.88, 0.72, 0.42, 0.38, 0.986);
    playChimeNote(audioContext, master, 392, 0.8, 0.36, 0.3, 0.98);

    window.setTimeout(() => audioContext.close(), 1320);
    return;
  }

  if (window.smartHomeBridge && window.smartHomeBridge.playNativePromptTone) {
    try {
      await window.smartHomeBridge.playNativePromptTone();
      return;
    } catch (error) {
      showDetailError("无法播放提示音", error.message);
    }
  } else {
    showDetailError("无法播放提示音", "当前运行环境不支持音频播放。");
  }
}

function playChimeNote(audioContext, output, frequency, delay, duration, volume, endRatio) {
  const oscillator = audioContext.createOscillator();
  const gain = audioContext.createGain();
  const start = audioContext.currentTime + delay;
  const end = start + duration;

  oscillator.type = "sine";
  oscillator.frequency.setValueAtTime(frequency, start);
  oscillator.frequency.exponentialRampToValueAtTime(frequency * endRatio, end);
  gain.gain.setValueAtTime(0.0001, start);
  gain.gain.exponentialRampToValueAtTime(volume, start + 0.055);
  gain.gain.exponentialRampToValueAtTime(volume * 0.36, start + duration * 0.56);
  gain.gain.exponentialRampToValueAtTime(0.0001, end);
  oscillator.connect(gain);
  gain.connect(output);
  oscillator.start(start);
  oscillator.stop(end + 0.04);
}

function onGattDisconnected() {
  const device = devices.find((item) => item.id === selectedId);
  if (device) {
    device.connected = false;
    device.status = "已断开";
    device.meta = "蓝牙连接已断开";
    renderDevices();
    renderDetail();
  }
}

async function provisionWifi(event) {
  event.preventDefault();
  if (!selectedGattServer || !selectedGattServer.connected) {
    showDetailError("设备未连接", "请先连接蓝牙服务，再写入无线网络配网信息。");
    return;
  }

  const data = new FormData(event.currentTarget);
  const ssid = String(data.get("ssid") || "").trim();
  const password = String(data.get("password") || "");
  const serviceUuid = String(data.get("serviceUuid") || "").trim();
  const characteristicUuid = String(data.get("characteristicUuid") || "").trim();

  if (!ssid || !serviceUuid || !characteristicUuid) {
    showDetailError("信息不完整", "无线网络名称、蓝牙服务标识和写入特征标识都需要填写。");
    return;
  }

  try {
    const service = await selectedGattServer.getPrimaryService(serviceUuid);
    const characteristic = await service.getCharacteristic(characteristicUuid);
    const payload = new TextEncoder().encode(JSON.stringify({ ssid, password }));
    await characteristic.writeValue(payload);
    showDetailError("无线网络配网已写入", "设备是否成功联网取决于它的厂商协议和固件支持。");
  } catch (error) {
    showDetailError("无线网络配网写入失败", error.message);
  }
}

function forgetSelectedDevice() {
  const index = devices.findIndex((item) => item.id === selectedId);
  if (index >= 0) {
    devices.splice(index, 1);
  }
  selectedBluetoothDevice = null;
  selectedGattServer = null;
  selectedServices = [];
  selectedId = devices[0] ? devices[0].id : "";
  renderDevices();
  renderDetail();
}

function showDetailError(title, message) {
  detail.innerHTML = `<p class="eyebrow">Status</p><h2>${title}</h2><p class="notice">${message}</p><div class="action-row"><button class="primary-button" type="button" id="backToScanButton">继续扫描</button><button class="text-button wide" type="button" id="errorToneButton">提示音</button></div>`;
  document.querySelector("#backToScanButton").addEventListener("click", () => scan("known"));
  document.querySelector("#errorToneButton").addEventListener("click", playPromptTone);
}

document.querySelectorAll(".tab").forEach((tab) => {
  tab.addEventListener("click", () => {
    activeRoom = tab.dataset.room;
    document.querySelectorAll(".tab").forEach((item) => item.classList.toggle("active", item === tab));
    const next = devices.find((device) => activeRoom === "all" || device.roomId === activeRoom);
    if (next) selectedId = next.id;
    renderDevices();
    renderDetail();
  });
});
document.querySelector("#scanSmallButton").addEventListener("click", () => scan("known"));
document.querySelector("#addButton").addEventListener("click", openAddDeviceModal);
layoutButton.addEventListener("click", (event) => {
  event.stopPropagation();
  closeBluetoothMenu();
  toggleLayoutMenu();
});
layoutMenu.addEventListener("click", (event) => {
  event.stopPropagation();
  const actionButton = event.target.closest("[data-layout-action]");
  if (actionButton && layoutMenu.contains(actionButton)) {
    const action = actionButton.dataset.layoutAction;
    closeLayoutMenu();
    window.requestAnimationFrame(() => {
      if (action === "system-split") triggerSystemSplitView();
      else restoreWindowLayout();
    });
    return;
  }
  const button = event.target.closest("[data-layout]");
  if (!button || !layoutMenu.contains(button)) return;
  const layout = button.dataset.layout;
  closeLayoutMenu();
  window.requestAnimationFrame(() => applyWindowLayout(layout));
});
bluetoothStatusButton.addEventListener("click", (event) => {
  event.stopPropagation();
  closeLayoutMenu();
  toggleBluetoothMenu();
});
bluetoothPowerButton.addEventListener("click", (event) => {
  event.stopPropagation();
  toggleBluetoothPower();
});
bluetoothMenuScanButton.addEventListener("click", async () => {
  renderBluetoothMenuDiscovered([], true);
  if (!window.smartHomeBridge || !window.smartHomeBridge.scanNearbyBluetoothDevices) {
    renderBluetoothMenuDiscovered([], false);
    return;
  }
  const foundDevices = await window.smartHomeBridge.scanNearbyBluetoothDevices();
  mergeSystemBluetoothDevices(foundDevices);
  renderBluetoothMenuDiscovered(foundDevices, false);
});
document.querySelector("#closeDeviceModal").addEventListener("click", closeDeviceModal);
document.querySelector("#modalDoneButton").addEventListener("click", closeDeviceModal);
deviceModal.addEventListener("click", (event) => {
  if (event.target === deviceModal) closeDeviceModal();
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") {
    closeDeviceModal();
    closeFloatingSurfaces();
  }
});
window.addEventListener("resize", closeFloatingSurfaces);
document.addEventListener("click", (event) => {
  if (!bluetoothMenu.contains(event.target) && !event.target.closest("#bluetoothStatusButton")) {
    closeBluetoothMenu();
  }
  if (!layoutMenu.contains(event.target) && !event.target.closest("#layoutButton")) {
    closeLayoutMenu();
  }
});

if (window.smartHomeBridge) {
  if (window.smartHomeBridge.onWindowLayoutChanging) {
    window.smartHomeBridge.onWindowLayoutChanging(closeFloatingSurfaces);
  }
  window.smartHomeBridge.onBluetoothDevices((bluetoothDevices) => {
    renderNearby(bluetoothDevices, false);
    if (deviceModal.classList.contains("open")) {
      modalDeviceList.innerHTML = renderModalDeviceRows(false, bluetoothDevices);
      bindBluetoothDeviceButtons(modalDeviceList);
      bindSystemDeviceButtons(modalDeviceList);
    }
  });
}

refreshBluetoothPowerButton();
window.setInterval(refreshBluetoothPowerButton, 4000);
window.addEventListener("focus", refreshBluetoothPowerButton);

renderDevices();
renderDetail();
renderNearby();
