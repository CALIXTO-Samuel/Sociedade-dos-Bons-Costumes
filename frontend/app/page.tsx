"use client";

import { Canvas, useFrame } from "@react-three/fiber";
import { Environment, OrbitControls, PerspectiveCamera } from "@react-three/drei";
import { useRef } from "react";
import * as THREE from "three";

function Walker() {
  const group = useRef<THREE.Group>(null);
  useFrame(({ clock }) => {
    if (group.current) group.current.position.y = 0.06 + Math.sin(clock.elapsedTime * 1.7) * 0.025;
  });
  return (
    <group ref={group} position={[0, 0, 0]}>
      <mesh position={[0, 1.05, 0]} castShadow><capsuleGeometry args={[0.28, 0.72, 6, 12]} /><meshStandardMaterial color="#343d39" roughness={0.82} /></mesh>
      <mesh position={[0, 1.62, 0]} castShadow><sphereGeometry args={[0.22, 20, 20]} /><meshStandardMaterial color="#b58e70" roughness={0.9} /></mesh>
      <mesh position={[0, 1.84, 0]} castShadow><cylinderGeometry args={[0.2, 0.2, 0.12, 20]} /><meshStandardMaterial color="#202522" roughness={0.8} /></mesh>
    </group>
  );
}

function Street() {
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.04, 0]} receiveShadow>
        <planeGeometry args={[40, 40]} /><meshStandardMaterial color="#66675b" roughness={1} />
      </mesh>
      {[-5, 5].map((x) => (
        <group key={x} position={[x, 0, -5]}>
          <mesh position={[0, 2.2, 0]} castShadow receiveShadow><boxGeometry args={[4.4, 4.4, 4]} /><meshStandardMaterial color={x < 0 ? "#776b5d" : "#625e54"} roughness={1} /></mesh>
          <mesh position={[0, 4.65, 0]} castShadow><coneGeometry args={[3.2, 1.4, 4]} /><meshStandardMaterial color="#343b35" roughness={1} /></mesh>
          <mesh position={[0, 1.3, 2.02]}><boxGeometry args={[0.9, 1.8, 0.08]} /><meshStandardMaterial color="#282b28" /></mesh>
          {[-1.2, 1.2].map((wx) => <mesh key={wx} position={[wx, 2.7, 2.04]}><boxGeometry args={[0.72, 0.85, 0.08]} /><meshStandardMaterial color="#c4a36d" emissive="#4a3218" emissiveIntensity={0.25} /></mesh>)}
        </group>
      ))}
      {[-2.2, 2.2].map((x) => <mesh key={x} position={[x, 0.95, -1.2]} castShadow><cylinderGeometry args={[0.09, 0.12, 1.9, 8]} /><meshStandardMaterial color="#292e2b" /></mesh>)}
    </group>
  );
}

export default function Home() {
  return (
    <main className="home">
      <header className="topbar"><div className="brand">Ashbourne · 1847</div><div className="topnote">Uma sociedade em movimento</div></header>
      <section className="hero">
        <div className="copy">
          <div className="eyebrow">Uma cidade. Mil destinos.</div>
          <h1>A Sociedade dos Bons Costumes</h1>
          <p className="intro">Em Ashbourne, seu nome não determina seu futuro. Conheça seus habitantes, descubra oportunidades e construa uma vida em uma cidade que continua a existir mesmo quando você parte.</p>
          <div className="actions"><button className="action" type="button" disabled title="A criação de personagem será implementada na próxima etapa">Em breve · Criar personagem</button><button className="action secondary" type="button" onClick={() => window.open("https://github.com/CALIXTO-Samuel/Sociedade-dos-Bons-Costumes", "_blank", "noopener,noreferrer")}>Acompanhar projeto</button></div>
        </div>
        <div className="scene"><Canvas shadows dpr={[1, 1.5]}><PerspectiveCamera makeDefault position={[7, 5, 8]} fov={42} /><color attach="background" args={["#202a26"]} /><fog attach="fog" args={["#202a26", 12, 27]} /><ambientLight intensity={0.8} /><directionalLight position={[5, 9, 4]} intensity={2.2} castShadow shadow-mapSize={[1024, 1024]} /><Street /><Walker /><Environment preset="city" /><OrbitControls target={[0, 1, 0]} minDistance={5} maxDistance={15} maxPolarAngle={Math.PI / 2.05} /></Canvas><div className="scene-label">Ashbourne · estudo visual inicial</div></div>
      </section>
      <div className="footer-note">Projeto em desenvolvimento · primeira prévia visual</div>
    </main>
  );
}
