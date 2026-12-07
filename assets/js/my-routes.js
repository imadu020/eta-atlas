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

  /* A group entry: one destination system checked for 2–4 travellers.
     Stored in the same list, told apart by its `group` array of passport
     slugs (a single route never carries one). Device-only, like routes. */
  function isValidGroup(r) {
    return !!r && Array.isArray(r.group) && r.group.length >= 2 && r.group.length <= 4 &&
      r.group.every(function (p) { return typeof p === "string" && p !== ""; }) &&
      typeof r.system === "string" && r.system !== "" &&
      typeof r.checked === "string" && /^\d{4}-\d{2}-\d{2}$/.test(r.checked);
  }

  function isValidEntry(r) { return isValidRoute(r) || isValidGroup(r); }

  function createStore(storage) {
    function load() {
      var raw;
      try { raw = storage.getItem(KEY); } catch (e) { return []; }
      if (!raw) return [];
      var parsed;
      try { parsed = JSON.parse(raw); } catch (e) { return []; }
      if (!Array.isArray(parsed)) return [];
      return parsed.filter(isValidEntry).slice(0, MAX_ROUTES);
    }
    function persist(routes) {
      try { storage.setItem(KEY, JSON.stringify(routes)); } catch (e) { /* storage full/blocked: fail quietly */ }
      return routes;
    }
    function sameEntry(a, b) {
      if (isValidGroup(a) || isValidGroup(b)) {
        return isValidGroup(a) && isValidGroup(b) && a.system === b.system &&
          a.group.join(",") === b.group.join(",");
      }
      return a.passport === b.passport && a.system === b.system;
    }
    function save(route) {
      if (!isValidEntry(route)) return load();
      var routes = load().filter(function (r) { return !sameEntry(r, route); });
      var entry = {
        system: route.system,
        headline: typeof route.headline === "string" ? route.headline : "",
        checked: route.checked
      };
      if (isValidGroup(route)) entry.group = route.group.slice(0, 4);
      else entry.passport = route.passport;
      routes.unshift(entry);
      return persist(routes.slice(0, MAX_ROUTES));
    }
    function remove(passport, system) {
      return persist(load().filter(function (r) {
        return !(!isValidGroup(r) && r.passport === passport && r.system === system);
      }));
    }
    function removeGroup(group, system) {
      var probe = { group: group, system: system, checked: "2000-01-01" };
      return persist(load().filter(function (r) { return !sameEntry(r, probe); }));
    }
    function clear() {
      try { storage.removeItem(KEY); } catch (e) { /* ignore */ }
      return [];
    }
    return { load: load, save: save, remove: remove, removeGroup: removeGroup, clear: clear, KEY: KEY };
  }

  var api = { createStore: createStore, KEY: KEY, isValidRoute: isValidRoute, isValidGroup: isValidGroup };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  global.MyRoutes = api;
})(typeof window !== "undefined" ? window : globalThis);
