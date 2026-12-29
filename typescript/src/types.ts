/** `ha` Hausa, `dje` Zarma, `ff` Fulfulde, `kr` Kanuri, `tmh` Tamasheq, `fr` French. */
export type Language = "ha" | "dje" | "fr" | "ff" | "kr" | "tmh";
/**
 * A voice is a language plus a number: `female-1` in Hausa and `female-1` in Zarma are two different voices.
 * `voices()` lists the numbers of each language. Any string is accepted too, so a voice added later works without an
 * update.
 */
export type Voice =
  | "female-1" | "female-2" | "female-3"
  | "male-1" | "male-2" | "male-3" | "male-4" | "male-5"
  | (string & {});
export type SpeechFormat = "wav" | "mp3" | "opus";
/** Audio to send: any of WAV, MP3, M4A/AAC, OGG/Opus, WebM or FLAC, up to 25 MB and 5 minutes. */
export type AudioInput = Blob | ArrayBuffer | ArrayBufferView;

export interface Transcription {
  model: string;
  /** What was said, in lower case, without punctuation. */
  text: string;
  language: string;
  /** The length of the audio sent: what was counted. */
  audio_seconds: number;
}

export interface Translation {
  model: string;
  source: "ha" | "fr";
  target: "ha" | "fr";
  /** The text sent, or what was heard in the audio. */
  source_text: string;
  /** The translation. */
  text: string;
  /** Text requests: the characters translated. */
  characters?: number;
  /** Audio requests: the length of the audio sent. */
  audio_seconds?: number;
  /** With includeAudio: the translation spoken, base64 WAV. */
  audio?: string | null;
}

export interface ConverseTurn {
  model: string;
  /** The voice that answered: the one you asked for, or the language's default number. */
  voice: string;
  /** @deprecated Read `voice`: this is the same value, kept for older code. */
  persona: string;
  /** The language of the turn: what the person spoke and the agent answered in. */
  language: string;
  session_id: string | null;
  /** What the person said, as text. */
  heard: string;
  /** The answer, as text. */
  reply: string;
  /** The answer spoken, base64 WAV. */
  audio: string;
  sample_rate: number;
  /** Audio sent plus the reply: what was counted. */
  audio_seconds: number;
}

export interface Usage {
  month_audio_seconds_used: number;
  month_audio_seconds_limit: number;
}

export interface Model {
  id: string;
  task: string;
  endpoint: string;
  scope: string;
  languages: Language[];
  /** `beta` or `research`. */
  status: string;
}

export interface VoiceInfo {
  /** The voice's number in its language, such as `female-1`. */
  id: string;
  /** The voice's language. A number means something only with its language. */
  language: Language;
  /** The same language, as a list, kept for older code. */
  languages: Language[];
  gender: "female" | "male";
  /** True for the voice that speaks when a request in this language names none. */
  default: boolean;
  /** Such as "Female voice 1 in Hausa". */
  description: string;
  /** The emotions the voice has in this language, such as `neutral`. */
  emotions: string[];
}
