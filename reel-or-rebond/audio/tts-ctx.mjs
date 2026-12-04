// usage : node audio/tts-ctx.mjs <voice_id> <texte> <avant> <après> <sortie> : une phrase seule, raccord avec le texte qui l'entoure
import fs from "fs";
const K = process.env.ELEVENLABS_API_KEY, [VOICE, text, prev, next, out] = process.argv.slice(2);
const r = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${VOICE}/with-timestamps?output_format=mp3_44100_128`, {
  method: "POST", headers: { "xi-api-key": K, "content-type": "application/json" },
  body: JSON.stringify({ text, previous_text: prev, next_text: next, model_id: "eleven_v4", language_code: "fr", voice_settings: { stability: 0.3, similarity_boost: 0.3 } })
});
if (!r.ok) { console.error(r.status, await r.text()); process.exit(1); }
const j = await r.json();
fs.writeFileSync(out + ".mp3", Buffer.from(j.audio_base64, "base64"));
fs.writeFileSync(out + ".json", JSON.stringify(j.alignment));
console.log("ok", out);
