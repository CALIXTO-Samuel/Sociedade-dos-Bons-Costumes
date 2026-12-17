"use client";

import Link from "next/link";
import { Canvas, useFrame } from "@react-three/fiber";
import { Environment } from "@react-three/drei";
import { Suspense, useEffect, useMemo, useRef, useState } from "react";
import * as THREE from "three";

type Origin = "Muito pobre" | "Trabalhador" | "Trabalhador estável";
type Character = { id: string; name: string; origin: "very_poor" | "worker" | "stable_worker"; profession: string | null; money_pence: number; money_display: string; date: { year: number; month: number; month_name: string; day: number; hour: number; minute: number }; energy: number; reputation: number; skills: Record<string, number>; met_npcs: string[]; journal: string[] };
const API_URL = process.env.NEXT_PUBLIC_ASHBOURNE_API_URL ?? "http://localhost:8000";
const ORIGIN_API: Record<Origin, Character["origin"]> = { "Muito pobre": "very_poor", "Trabalhador": "worker", "Trabalhador estável": "stable_worker" };
type Person = { id: string; name: string; role: string; x: number; z: number; color: string; lines: string[] };

const SAVE_KEY = "ashbourne-save-v1";
const PEOPLE: Person[] = [
  { id: "margaret", name: "Margaret Whitmore", role: "Livreira", x: -5, z: -2, color: "#6e8c78", lines: ["A biblioteca pública está aberta a todos. O conhecimento não deveria depender da fortuna de uma família.", "Chegaram novos volumes à Grande Biblioteca. Há obras de Dickens e estudos recentes sobre a natureza."] },
  { id: "thomas", name: "Thomas Reed", role: "Jornalista", x: 5, z: -3, color: "#8d6f55", lines: ["A Gazeta prepara uma edição sobre as condições de trabalho nos bairros industriais.", "Ouvi rumores na estação. Ainda estou verificando os fatos antes de publicar qualquer coisa."] },
  { id: "eliza", name: "Eliza Moore", role: "Comerciante", x: 3, z: 5, color: "#7b7794", lines: ["Bom dia. Minha loja vende artigos de uso diário. Os preços estão expostos na entrada.", "A feira costuma movimentar a praça. É uma boa ocasião para conhecer os moradores."] },
  { id: "arthur", name: "Arthur Bell", role: "Funcionário da estação", x: -5, z: 5, color: "#9a7651", lines: ["A próxima composição parte mais tarde. A viagem local é curta e retorna a esta estação.", "O telégrafo trouxe notícias de outras cidades. Nem todas são fáceis de decifrar."] },
];

function Building({ position, color, width = 5, height = 4.5 }: { position: [number, number, number]; color: string; width?: number; height?: number }) {
  return <group position={position}>
    <mesh position={[0, height / 2, 0]} castShadow receiveShadow><boxGeometry args={[width, height, 4]} /><meshStandardMaterial color={color} roughness={0.95} /></mesh>
    <mesh position={[0, height + 0.65, 0]} castShadow><coneGeometry args={[width * 0.78, 1.3, 4]} /><meshStandardMaterial color="#343b35" roughness={1} /></mesh>
    <mesh position={[0, 1.15, 2.02]}><boxGeometry args={[0.9, 2.3, 0.08]} /><meshStandardMaterial color="#282b28" /></mesh>
    {[-1.45, 1.45].map((x) => <group key={x} position={[x, 2.7, 2.04]}>
      <mesh><boxGeometry args={[0.85, 1.05, 0.08]} /><meshStandardMaterial color="#d0b17d" emissive="#805d2d" emissiveIntensity={0.24} /></mesh>
      <mesh position={[0, 0, 0.06]}><boxGeometry args={[0.08, 1.15, 0.08]} /><meshStandardMaterial color="#3c3026" /></mesh>
    </group>)}
  </group>;
}

function Town() {
  return <group>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.08, 0]} receiveShadow><planeGeometry args={[42, 42]} /><meshStandardMaterial color="#777466" roughness={1} /></mesh>
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.045, 0]}><circleGeometry args={[5.2, 48]} /><meshStandardMaterial color="#9b927d" roughness={1} /></mesh>
    <Building position={[-10, 0, -9]} color="#756a5c" width={6} />
    <Building position={[0, 0, -11]} color="#665e52" width={6.5} />
    <Building position={[10, 0, -9]} color="#786c5c" width={6} />
    <Building position={[-11, 0, 9]} color="#665d53" width={6} />
    <Building position={[11, 0, 9]} color="#756858" width={6} />
    <group position={[0, 0, 0]}>
      <mesh position={[0, 0.32, 0]} castShadow><cylinderGeometry args={[1.15, 1.35, 0.65, 32]} /><meshStandardMaterial color="#aaa18d" /></mesh>
      <mesh position={[0, 1.05, 0]}><cylinderGeometry args={[0.82, 0.82, 0.9, 32]} /><meshStandardMaterial color="#8e9d98" /></mesh>
      <mesh position={[0, 1.55, 0]}><sphereGeometry args={[0.35, 20, 16]} /><meshStandardMaterial color="#b5c4bb" /></mesh>
    </group>
    {[-7, 7].map((x) => [-6, 6].map((z) => <group key={x + "-" + z} position={[x, 0, z]}>
      <mesh position={[0, 1.5, 0]} castShadow><cylinderGeometry args={[0.11, 0.16, 3, 8]} /><meshStandardMaterial color="#3d342b" /></mesh>
      <mesh position={[0, 3.15, 0]}><sphereGeometry args={[0.28, 12, 12]} /><meshStandardMaterial color="#d4b77e" emissive="#c79d53" emissiveIntensity={0.7} /></mesh>
    </group>))}
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.02, 0]}><ringGeometry args={[5.5, 6.2, 48]} /><meshStandardMaterial color="#514d42" /></mesh>
  </group>;
}

function PersonMesh({ person }: { person: Person }) {
  return <group position={[person.x, 0, person.z]}>
    <mesh position={[0, 1.05, 0]} castShadow><capsuleGeometry args={[0.28, 0.72, 5, 10]} /><meshStandardMaterial color={person.color} roughness={0.9} /></mesh>
    <mesh position={[0, 1.62, 0]} castShadow><sphereGeometry args={[0.22, 16, 16]} /><meshStandardMaterial color="#c49b7b" /></mesh>
    <mesh position={[0, 1.83, 0]}><cylinderGeometry args={[0.23, 0.23, 0.13, 16]} /><meshStandardMaterial color="#292823" /></mesh>
  </group>;
}

function Player({ positionRef }: { positionRef: React.MutableRefObject<THREE.Vector3> }) {
  const group = useRef<THREE.Group>(null);
  const keys = useRef<Record<string, boolean>>({});
  useEffect(() => {
    const down = (e: KeyboardEvent) => { if (["KeyW","KeyA","KeyS","KeyD","ArrowUp","ArrowDown","ArrowLeft","ArrowRight","ShiftLeft","ShiftRight"].includes(e.code)) { keys.current[e.code] = true; if (e.code.startsWith("Arrow")) e.preventDefault(); } };
    const up = (e: KeyboardEvent) => { keys.current[e.code] = false; };
    window.addEventListener("keydown", down); window.addEventListener("keyup", up);
    return () => { window.removeEventListener("keydown", down); window.removeEventListener("keyup", up); };
  }, []);
  useFrame(({ camera }, delta) => {
    if (!group.current) return;
    const k = keys.current;
    const forward = Number(k.KeyS || k.ArrowDown) - Number(k.KeyW || k.ArrowUp);
    const side = Number(k.KeyD || k.ArrowRight) - Number(k.KeyA || k.ArrowLeft);
    const direction = new THREE.Vector3(side, 0, forward);
    if (direction.lengthSq() > 0) {
      direction.normalize();
      const speed = (k.ShiftLeft || k.ShiftRight ? 6.2 : 3.6) * delta;
      group.current.position.addScaledVector(direction, speed);
      group.current.position.x = THREE.MathUtils.clamp(group.current.position.x, -16, 16);
      group.current.position.z = THREE.MathUtils.clamp(group.current.position.z, -16, 16);
      group.current.rotation.y = Math.atan2(direction.x, direction.z);
    }
    positionRef.current.copy(group.current.position);
    const target = new THREE.Vector3(group.current.position.x + 8, 7, group.current.position.z + 10);
    camera.position.lerp(target, 1 - Math.exp(-4 * delta));
    camera.lookAt(group.current.position.x, 1, group.current.position.z);
  });
  return <group ref={group} position={[0, 0, 3]}>
    <mesh position={[0, 1.05, 0]} castShadow><capsuleGeometry args={[0.29, 0.75, 6, 12]} /><meshStandardMaterial color="#344a45" roughness={0.82} /></mesh>
    <mesh position={[0, 1.65, 0]} castShadow><sphereGeometry args={[0.23, 20, 20]} /><meshStandardMaterial color="#bd9678" roughness={0.9} /></mesh>
    <mesh position={[0, 1.88, 0]} castShadow><cylinderGeometry args={[0.26, 0.26, 0.14, 20]} /><meshStandardMaterial color="#252923" /></mesh>
  </group>;
}

function GameScene({ positionRef }: { positionRef: React.MutableRefObject<THREE.Vector3> }) {
  return <Canvas shadows dpr={[1, 1.5]} camera={{ position: [8, 7, 13], fov: 48 }}>
    <color attach="background" args={["#b9b2a0"]} /><fog attach="fog" args={["#b9b2a0", 25, 55]} />
    <ambientLight intensity={1.1} /><directionalLight position={[8, 14, 7]} intensity={2.1} castShadow shadow-mapSize={[1024, 1024]} />
    <Suspense fallback={null}><Environment preset="city" /></Suspense>
    <Town />
    {PEOPLE.map(person => <PersonMesh key={person.id} person={person} />)}
    <Player positionRef={positionRef} />
  </Canvas>;
}

export default function GamePage() {
  const positionRef = useRef(new THREE.Vector3(0, 0, 3));
  const [character, setCharacter] = useState<Character | null>(null);
  const [ready, setReady] = useState(false);
  const [name, setName] = useState("");
  const [origin, setOrigin] = useState<Origin>("Trabalhador");
  const [profession, setProfession] = useState("Sem profissão definida");
  const [dialogue, setDialogue] = useState<{ name: string; role: string; text: string } | null>(null);
  const [notice, setNotice] = useState("Explore a praça e converse com os moradores.");
  const [panel, setPanel] = useState<"none" | "journal" | "help">("none");
  const saving = character ? "Progresso salvo" : "Novo jogo";
  const interactButtonRef = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    try {
      const saved = localStorage.getItem(SAVE_KEY);
      if (saved) {
        const local = JSON.parse(saved) as Partial<Character>;
        if (local.id) {
          fetch(API_URL + "/characters/" + local.id)
            .then(response => response.ok ? response.json() : Promise.reject(new Error("Personagem não encontrada no servidor.")))
            .then(data => setCharacter(data as Character))
            .catch(() => setNotice("Não foi possível recuperar a personagem no servidor. Verifique se o backend está ativo."));
        } else {
          localStorage.removeItem(SAVE_KEY);
          console.info("Salvamento antigo removido por incompatibilidade de formato.");
        }
      }
    } catch (error) { console.warn("Não foi possível carregar o salvamento anterior.", error); }
    queueMicrotask(() => setReady(true));
  }, []);

  useEffect(() => {
    if (!character) return;
    try { localStorage.setItem(SAVE_KEY, JSON.stringify(character)); }
    catch (error) { console.error("Falha ao salvar o progresso de Ashbourne.", error); }
  }, [character]);

  const nearest = useMemo(() => PEOPLE, []);
  async function createCharacter() {
    const cleanName = name.trim().slice(0, 28);
    if (!cleanName) { setNotice("Escolha um nome para continuar."); return; }
    try {
      const response = await fetch(API_URL + "/characters", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: cleanName, origin: ORIGIN_API[origin], profession: profession === "Sem profissão definida" ? null : profession }),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail ?? "Não foi possível criar a personagem.");
      setCharacter(data as Character);
      setNotice("Personagem criada pelo motor de regras de Ashbourne.");
    } catch (error) { setNotice(error instanceof Error ? error.message : "Não foi possível conectar ao servidor do jogo."); }
  }

  async function applyAction(action: "talk" | "rest", targetId?: string, distance?: number) {
    if (!character) return false;
    try {
      const response = await fetch(API_URL + "/characters/" + character.id + "/actions", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ action, target_id: targetId, distance_m: distance }),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail ?? "Ação recusada pelo motor do jogo.");
      setCharacter(data.character as Character); setNotice(data.message); return true;
    } catch (error) { setNotice(error instanceof Error ? error.message : "Não foi possível validar a ação no servidor."); return false; }
  }

  async function interact() {
    if (!character) return;
    const pos = positionRef.current;
    const person = nearest.map(p => ({ p, d: Math.hypot(pos.x - p.x, pos.z - p.z) })).sort((a,b) => a.d-b.d)[0];
    if (!person || person.d > 3.8) { setNotice("Não há ninguém próximo. Aproxime-se de um morador para conversar."); return; }
    const accepted = await applyAction("talk", person.p.id, person.d);
    if (!accepted) return;
    const line = person.p.lines[Math.floor(Math.random() * person.p.lines.length)];
    setDialogue({ name: person.p.name, role: person.p.role, text: line });
  }

  async function rest() { if (character) await applyAction("rest"); }

  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.code !== "KeyE" || event.repeat) return;
      if (!character || dialogue || panel !== "none") return;
      event.preventDefault();
      void interact();
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [character, dialogue, panel]);

  if (!ready) return <main className="game-loading">Preparando Ashbourne…</main>;
  return <main className="game-shell">
    <div className="game-world"><GameScene positionRef={positionRef} /></div>
    <header className="game-topbar">
      <Link href="/" className="game-brand">ASHBOURNE <span>· 1888</span></Link>
      <div className="game-date">Dia {character?.date.day ?? 1} · {String(character?.date.hour ?? 9).padStart(2,"0")}:{String(character?.date.minute ?? 0).padStart(2,"0")}</div>
      <div className="save-status">{saving}</div>
    </header>
    {character && <>
      <section className="player-card">
        <span className="player-name">{character.name}</span>
        <span>{character.origin === "very_poor" ? "Muito pobre" : character.origin === "stable_worker" ? "Trabalhador estável" : "Trabalhador"}</span>
        <span>{character.profession ?? "Sem profissão definida"}</span>
        <span>{character.money_display}</span>
      </section>
      <section className="game-bottom">
        <div className="game-hint"><b>WASD</b> mover · <b>Shift</b> correr · <b>E</b> conversar</div>
        <div className="game-actions">
          <button ref={interactButtonRef} onClick={interact}>Conversar <kbd>E</kbd></button>
          <button onClick={rest}>Descansar 1h</button>
          <button onClick={() => setPanel(panel === "journal" ? "none" : "journal")}>Diário</button>
          <button onClick={() => setPanel(panel === "help" ? "none" : "help")}>Ajuda</button>
        </div>
      </section>
    </>}
    <div className="game-notice">{notice}</div>
    {dialogue && <section className="dialogue-card">
      <button className="dialogue-close" onClick={() => setDialogue(null)} aria-label="Fechar">×</button>
      <div className="dialogue-role">{dialogue.role}</div><h2>{dialogue.name}</h2><p>“{dialogue.text}”</p>
      <button className="dialogue-ok" onClick={() => setDialogue(null)}>Encerrar conversa</button>
    </section>}
    {panel === "journal" && character && <section className="side-panel">
      <button className="dialogue-close" onClick={() => setPanel("none")}>×</button>
      <div className="dialogue-role">REGISTROS PESSOAIS</div><h2>Diário</h2>
      <ul>{character.journal.slice().reverse().map((n,i)=><li key={i}>{n}</li>)}</ul>
      <p>Reputação: {character.reputation}</p><p>Energia: {character.energy}/100</p>
      <p>Moradores conhecidos: {character.met_npcs.length}</p>
    </section>}
    {panel === "help" && <section className="side-panel">
      <button className="dialogue-close" onClick={() => setPanel("none")}>×</button>
      <div className="dialogue-role">COMO JOGAR</div><h2>Controles</h2>
      <p>Use W, A, S e D para caminhar. Segure Shift para correr. Aproxime-se de um morador e escolha “Conversar” ou pressione E. O tempo avança quando você realiza ações relevantes.</p>
      <p>O estado da personagem é salvo no servidor local; o navegador guarda apenas seu identificador.</p>
    </section>}
    {!character && <div className="creation-backdrop"><section className="creation-card">
      <div className="dialogue-role">ASHBOURNE · 1888</div><h1>Uma nova vida começa.</h1>
      <p>Crie sua personagem. Sua origem influencia as condições iniciais, mas não determina seu futuro.</p>
      <label>Nome da personagem<input value={name} onChange={e=>setName(e.target.value)} maxLength={28} placeholder="Como será conhecida?" /></label>
      <label>Origem social<select value={origin} onChange={e=>setOrigin(e.target.value as Origin)}><option>Muito pobre</option><option>Trabalhador</option><option>Trabalhador estável</option></select></label>
      <label>Ocupação inicial<select value={profession} onChange={e=>setProfession(e.target.value)}><option>Sem profissão definida</option><option>Aprendiz</option><option>Comerciante</option><option>Jornalista</option><option>Professor</option><option>Artesão</option></select></label>
      <button className="creation-submit" onClick={createCharacter}>Entrar em Ashbourne</button>
      <small>Seu progresso será salvo no servidor local. Inicie o backend antes de criar a personagem.</small>
    </section></div>}
  </main>;
}
