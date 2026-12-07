/* ETA Atlas "My routes" — saved passport -> destination check results.
   Storage is browser localStorage ONLY, on this device, in this browser.
   Nothing is sent to a server. This module is deliberately free of DOM
   rendering so the persistence behaviour can be unit-tested in Node:
   create a store with any {getItem,setItem,removeItem} storage object. */
(function (global) {
  "use strict";
  var KEY = "eta-atlas-my-routes-v1";
  var MAX_ROUTES = 30;

  function isValidRoute(r) {
    return !!r && typeof r.passport === "string" && r.passport !== "" &&
      typeof r.system === "string" && r.system !== "" &&
      typeof r.checked === "string" && /^\d{4}-\d{2}-\d{2}$/.test(r.checked);
  }

  function createStore(storage) {
    function load() {
      var raw;
      try { raw = storage.getItem(KEY); } catch (e) { return []; }
      if (!raw) return [];
      var parsed;
      try { parsed = JSON.parse(raw); } catch (e) { return []; }
      if (!Array.isArray(parsed)) return [];
      return parsed.filter(isValidRoute).slice(0, MAX_ROUTES);
    }
    function persist(routes) {
      try { storage.setItem(KEY, JSON.stringify(routes)); } catch (e) { /* storage full/blocked: fail quietly */ }
      return routes;
    }
    function save(route) {
      if (!isValidRoute(route)) return load();
      var routes = load().filter(function (r) {
        return !(r.passport === route.passport && r.system === route.system);
      });
      routes.unshift({
        passport: route.passport,
        system: route.system,
        headline: typeof route.headline === "string" ? route.headline : "",
        checked: route.checked
      });
      return persist(routes.slice(0, MAX_ROUTES));
    }
    function remove(passport, system) {
      return persist(load().filter(function (r) {
        return !(r.passport === passport && r.system === system);
      }));
    }
    function clear() {
      try { storage.removeItem(KEY); } catch (e) { /* ignore */ }
      return [];
    }
    return { load: load, save: save, remove: remove, clear: clear, KEY: KEY };
  }

  var api = { createStore: createStore, KEY: KEY, isValidRoute: isValidRoute };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  global.MyRoutes = api;
})(typeof window !== "undefined" ? window : globalThis);
