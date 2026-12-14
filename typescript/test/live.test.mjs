// Against the real API, only what costs nothing: NAMU_LIVE=1 node --test test/live.test.mjs (after npm run build).
import { test } from "node:test";
import assert from "node:assert/strict";
import { Namu, AuthenticationError } from "../dist/index.js";

const live = process.env.NAMU_LIVE === "1";

test("voices and models", { skip: !live && "set NAMU_LIVE=1" }, async () => {
  const c = new Namu({ apiKey: "" });
  const all = await c.voices();
  const listed = new Set(all.map((v) => `${v.language}/${v.id}`));
  for (const v of ["ha/female-1", "dje/female-1", "fr/male-1"]) assert.ok(listed.has(v), v);
  assert.deepEqual(all.filter((v) => v.language === "ha" && v.default).map((v) => v.id), ["female-1"]);
  assert.deepEqual([...new Set((await c.voices({ language: "dje" })).map((v) => v.language))], ["dje"]);
  const models = Object.fromEntries((await c.models()).map((m) => [m.id, m]));
  assert.deepEqual(Object.keys(models).sort(), ["speech-recognition", "speech-synthesis", "translation", "voice-agent"]);
  for (const l of ["ha", "dje", "fr"]) assert.ok(models["speech-recognition"].languages.includes(l), l);   // more languages may open
});

test("an unknown key is refused with a request id", { skip: !live && "set NAMU_LIVE=1" }, async () => {
  const c = new Namu({ apiKey: "namu_sk_" + "0".repeat(43), maxRetries: 0 });
  await assert.rejects(c.speech("Sannu"), (e) => e instanceof AuthenticationError && e.type === "invalid_api_key" && Boolean(e.requestId));
});
