# Manifiesto de corridas de agentes (extraído de la transcripción de la sesión)

Generado el 10-11-2026 con `publicacion/tools/manifiesto_corridas.py` a partir del registro de la sesión de Claude Code en la que se hizo el trabajo (22-09-2026 a 16-10-2026). Cada fila es un lanzamiento de agente: hora UTC del lanzamiento, descripción, tipo, modelo de la sesión que lo lanzó, informe que la instrucción pedía guardar y huella SHA-256 (12 dígitos) de la instrucción textual, que está completa en `PROMPTS-lectores.md` bajo el mismo número. Las reanudaciones tras un corte por límite de uso (mensajes "continuá tu tarea") no son lanzamientos nuevos y no figuran. No se registraron tiempos, costos ni tokens por corrida. Los lectores no recibieron más contexto que su instrucción y los archivos que ella nombra.

| # | Lanzamiento (UTC) | Descripción | Tipo | Modelo | Informe pedido | SHA-256 de la instrucción |
|---|---|---|---|---|---|---|
| 1 | 2026-09-22 16:40:22 | Auditar límites en Sección 4 | lector ciego | claude-fable-5-1 |  | `8c551ec19c83` |
| 2 | 2026-09-22 16:40:32 | Auditar límites en Secciones 5–6 | lector ciego | claude-fable-5-1 |  | `d6e58332c41d` |
| 3 | 2026-09-22 16:40:44 | Auditar límites en Secciones 7–9 | lector ciego | claude-fable-5-1 |  | `0ddca1a1bc7e` |
| 4 | 2026-09-22 16:40:56 | Auditar límites en Sección 10 y apéndices | lector ciego | claude-fable-5-1 |  | `c7d7c7e1d05d` |
| 5 | 2026-09-26 15:45:57 | Auditar Ri 2026, primera mitad | lector ciego | claude-fable-5-1 |  | `8cdccd038b53` |
| 6 | 2026-09-26 15:46:11 | Auditar Ri 2026, segunda mitad | lector ciego | claude-fable-5-1 |  | `89925514b9c0` |
| 7 | 2026-09-26 16:13:12 | Auditar Chae 2007 en ciego | lector ciego | claude-fable-5-1 |  | `5b54a221e780` |
| 8 | 2026-09-26 16:13:26 | Auditar Ramm 2017 en ciego | lector ciego | claude-fable-5-1 |  | `e74b2415019c` |
| 9 | 2026-09-26 17:25:02 | Auditar Mishra 2025, primera mitad | lector ciego | claude-fable-5-1 |  | `2eed693fd7cf` |
| 10 | 2026-09-26 17:25:15 | Auditar Mishra 2025, segunda mitad | lector ciego | claude-fable-5-1 |  | `288842414923` |
| 11 | 2026-09-26 17:25:52 | Auditar Xiong–Zhang 2025 en ciego | lector ciego | claude-fable-5-1 |  | `71132d953418` |
| 12 | 2026-09-26 17:26:08 | Auditar Li 2008 (RH) en ciego | lector ciego | claude-fable-5-1 |  | `dbdd40e7c04c` |
| 13 | 2026-09-26 17:26:31 | Auditar Djitte 2025 en ciego | lector ciego | claude-fable-5-1 |  | `436702e2f32e` |
| 14 | 2026-09-26 18:43:50 | Auditar GKP 2010 en ciego | lector ciego | claude-fable-5-1 |  | `39b9c9723d6b` |
| 15 | 2026-09-26 18:44:00 | Auditar Tao 2014 tramo 1 en ciego | lector ciego | claude-fable-5-1 |  | `46ea48d357f7` |
| 16 | 2026-09-26 18:44:08 | Auditar Tao 2014 tramo 2 en ciego | lector ciego | claude-fable-5-1 |  | `20df10dd398e` |
| 17 | 2026-09-26 19:36:51 | Auditar Ramm 2019/2021 en ciego | lector ciego | claude-fable-5-1 |  | `e59437e2b424` |
| 18 | 2026-09-26 19:37:39 | Auditar Otelbaev §6 en ciego (imágenes) | lector ciego | claude-fable-5-1 |  | `eb78875482ad` |
| 19 | 2026-09-27 12:46:46 | Auditar CIV 2026 tramo 1 | lector ciego | claude-fable-5-1 |  | `55694650618b` |
| 20 | 2026-09-27 12:46:59 | Auditar CIV 2026 tramo 2 | lector ciego | claude-fable-5-1 |  | `890c640e5524` |
| 21 | 2026-09-27 12:53:15 | Revisión adversarial corolario CIV | revisión adversarial | claude-fable-5-1 |  | `6da1d1c568d6` |
| 22 | 2026-10-01 10:05:46 | Lector ciego CMZ tramo 1 | lector ciego | claude-fable-5-1 | `informes/cmz-2024-tramo1.md` | `6a784d18b93d` |
| 23 | 2026-10-01 10:05:56 | Lector ciego CMZ tramo 2 | lector ciego | claude-fable-5-1 | `informes/cmz-2024-tramo2.md` | `95010ee395c0` |
| 24 | 2026-10-01 10:06:05 | Lector ciego Palasek | lector ciego | claude-fable-5-1 | `informes/palasek-2026-lector.md` | `642b929c909d` |
| 25 | 2026-10-01 10:06:14 | Lector ciego ABC tramo 1 | lector ciego | claude-fable-5-1 | `informes/abc-2026-tramo1.md` | `6ef2e4ba69bd` |
| 26 | 2026-10-01 10:06:24 | Lector ciego ABC tramo 2 | lector ciego | claude-fable-5-1 | `informes/abc-2026-tramo2.md` | `a20ec179fb23` |
| 27 | 2026-10-01 10:34:08 | Revisión adversarial del paper | revisión adversarial | claude-fable-5-1 | `informes/paper-revision-adversarial-1.md` | `f7f8290ff6ec` |
| 28 | 2026-10-01 12:02:57 | Revisión adversarial del paper (2) | revisión adversarial | claude-fable-5-1 | `informes/paper-revision-adversarial-1.md` | `04fa822e1c99` |
| 29 | 2026-10-08 08:25:25 | Lector ciego OAI-366 Mumford–Shah | lector ciego | claude-fable-5-1 | `informes/oai-366-lector.md` | `86f601557535` |
| 30 | 2026-10-08 08:25:37 | Lector ciego OAI-377 tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-377-tramo1.md` | `5f5963a74e77` |
| 31 | 2026-10-08 08:25:48 | Lector ciego OAI-377 tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-377-tramo2.md` | `091d661c70c0` |
| 32 | 2026-10-08 08:25:59 | Lector ciego OAI-375 tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-375-tramo1.md` | `073f7e5e00bf` |
| 33 | 2026-10-08 08:26:11 | Lector ciego OAI-375 tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-375-tramo2.md` | `37214ee7f5a3` |
| 34 | 2026-10-08 08:26:24 | Lector ciego OAI-375 tramo 3 | lector ciego | claude-fable-5-1 | `informes/oai-375-tramo3.md` | `cb909db64c92` |
| 35 | 2026-10-08 08:26:42 | Estado de la literatura etapa 1 | literatura (con web) | claude-fable-5-1 | `informes/oai-etapa1-literatura.md` | `b9b8652a2f2f` |
| 36 | 2026-10-08 08:56:53 | Lector ciego OAI-233prev tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-233prev-tramo1.md` | `a6781eaa8b6a` |
| 37 | 2026-10-08 08:57:03 | Lector ciego OAI-233prev tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-233prev-tramo2.md` | `41ebc87b82e1` |
| 38 | 2026-10-08 08:57:13 | Lector ciego OAI-233prev tramo 3 | lector ciego | claude-fable-5-1 | `informes/oai-233prev-tramo3.md` | `20b12fb0a2d1` |
| 39 | 2026-10-08 08:57:22 | Lector ciego OAI-232aprev tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-232aprev-tramo1.md` | `f2f87ec7a535` |
| 40 | 2026-10-08 08:57:32 | Lector ciego OAI-232aprev tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-232aprev-tramo2.md` | `bc7f352b9afa` |
| 41 | 2026-10-08 08:57:41 | Lector ciego OAI-232bprev tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-232bprev-tramo1.md` | `f1ee9f9b8ad0` |
| 42 | 2026-10-08 08:57:50 | Lector ciego OAI-232bprev tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-232bprev-tramo2.md` | `924392c73d30` |
| 43 | 2026-10-08 08:58:00 | Lector ciego OAI-376prev tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-376prev-tramo1.md` | `cf2b62c3c01b` |
| 44 | 2026-10-08 08:58:10 | Lector ciego OAI-376prev tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-376prev-tramo2.md` | `f165bc7a76aa` |
| 45 | 2026-10-09 01:50:09 | Lector ciego OAI-233prev tramo 3 | lector ciego | claude-fable-5-1 | `informes/oai-233prev-tramo3.md` | `b7cdfcf0b2e5` |
| 46 | 2026-10-09 02:21:29 | Lector ciego OAI-232a cur anillo | lector ciego | claude-fable-5-1 | `informes/oai-232acur-annulus.md` | `05d1f417c53b` |
| 47 | 2026-10-09 02:21:42 | Lector ciego OAI-233 cur núcleo local | lector ciego | claude-fable-5-1 | `informes/oai-233cur-kernel.md` | `d6d4cdea8a53` |
| 48 | 2026-10-09 02:21:54 | Lector ciego OAI-232b cur cortes | lector ciego | claude-fable-5-1 | `informes/oai-232bcur-cuts.md` | `58c990da7fb9` |
| 49 | 2026-10-09 02:22:07 | Lector ciego OAI-376 cur proyección | lector ciego | claude-fable-5-1 | `informes/oai-376cur-projection.md` | `3b3748eec456` |
| 50 | 2026-10-09 02:22:18 | Lector ciego OAI-226 double-dimer | lector ciego | claude-fable-5-1 | `informes/oai-226-lector.md` | `3e510cffc656` |
| 51 | 2026-10-09 02:22:29 | Lector ciego OAI-225 tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-225-tramo1.md` | `97b9aea0420c` |
| 52 | 2026-10-09 02:22:40 | Lector ciego OAI-225 tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-225-tramo2.md` | `fc2bea6df18c` |
| 53 | 2026-10-09 02:22:50 | Lector ciego OAI-225 tramo 3 | lector ciego | claude-fable-5-1 | `informes/oai-225-tramo3.md` | `f0a0b4ab272d` |
| 54 | 2026-10-09 02:23:32 | Literatura OAI etapa 3 (225, 226) | literatura (con web) | claude-fable-5-1 | `informes/oai-etapa3-literatura.md` | `42fddc7804b8` |
| 55 | 2026-10-09 09:51:11 | Lector ciego OAI-232b cur cortes | lector ciego | claude-fable-5-1 | `informes/oai-232bcur-cuts.md` | `7744319f0c70` |
| 56 | 2026-10-09 09:51:22 | Lector ciego OAI-226 double-dimer | lector ciego | claude-fable-5-1 | `informes/oai-226-lector.md` | `7cf921b69b18` |
| 57 | 2026-10-09 09:51:33 | Lector ciego OAI-225 tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-225-tramo2.md` | `9dee19aa0f39` |
| 58 | 2026-10-09 09:51:46 | Literatura OAI etapa 3 (225, 226) | literatura (con web) | claude-fable-5-1 | `informes/oai-etapa3-literatura.md` | `57afd4675b08` |
| 59 | 2026-10-15 12:09:39 | Lector ciego OAI-268 paper 1 Haldane | lector ciego | claude-fable-5-1 | `informes/oai-268-1-lector.md` | `add70b49769a` |
| 60 | 2026-10-15 12:09:50 | Lector ciego OAI-268 paper 2 boundary gap | lector ciego | claude-fable-5-1 | `informes/oai-268-2-lector.md` | `e23e947facb8` |
| 61 | 2026-10-15 12:10:03 | Lector ciego OAI-154 paper 1 | lector ciego | claude-fable-5-1 | `informes/oai-154-1-lector.md` | `adc8f6158f57` |
| 62 | 2026-10-15 12:10:14 | Lector ciego OAI-154 paper 2 fourfold | lector ciego | claude-fable-5-1 | `informes/oai-154-2-lector.md` | `381326c3b10f` |
| 63 | 2026-10-15 12:10:26 | Lector ciego OAI-154 paper 3 tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-154-3-tramo1.md` | `d5cb8062723c` |
| 64 | 2026-10-15 12:10:37 | Lector ciego OAI-154 paper 3 tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-154-3-tramo2.md` | `2788673a88f5` |
| 65 | 2026-10-15 12:10:48 | Lector ciego OAI-154 paper 4 tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-154-4-tramo1.md` | `17e6bc4e6f9e` |
| 66 | 2026-10-15 12:10:59 | Lector ciego OAI-154 paper 4 tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-154-4-tramo2.md` | `f806969fa1b2` |
| 67 | 2026-10-15 12:12:14 | Lector ciego Taming prev (ciego) | lector ciego | claude-fable-5-1 | `informes/oai-tamingprev-lector.md` | `0015e61dc719` |
| 68 | 2026-10-15 12:12:27 | Lector ciego OAI-376 compañero [11] | lector ciego | claude-fable-5-1 | `informes/oai-376-11-lector.md` | `f2f800230de8` |
| 69 | 2026-10-15 12:13:43 | Lector ciego Weil tramo A (ciego) | lector ciego | claude-fable-5-1 | `informes/oai-weilprev-tramoA.md` | `c00e61185dd0` |
| 70 | 2026-10-15 19:18:15 | Lector ciego Weil tramo A (ciego) | lector ciego | claude-fable-5-1 | `informes/oai-weilprev-tramoA.md` | `c00e61185dd0` |
| 71 | 2026-10-15 20:08:36 | Lector ciego OAI-086 tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-086-tramo1.md` | `44274147d08b` |
| 72 | 2026-10-15 20:08:51 | Lector ciego OAI-086 tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-086-tramo2.md` | `964ed6cf17e0` |
| 73 | 2026-10-15 20:09:08 | Lector ciego OAI-086 tramo 3 | lector ciego | claude-fable-5-1 | `informes/oai-086-tramo3.md` | `48e8a3f70731` |
| 74 | 2026-10-15 20:09:24 | Lector ciego OAI-086 tramo 4 | lector ciego | claude-fable-5-1 | `informes/oai-086-tramo4.md` | `b64fab83bf5b` |
| 75 | 2026-10-15 20:09:39 | Literatura OAI-086 trilinear Hilbert | literatura (con web) | claude-fable-5-1 | `informes/oai-086-literatura.md` | `f003fc679afa` |
| 76 | 2026-10-15 21:24:56 | Lector ciego OAI-079 tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-079-tramo1.md` | `ffd3188924b9` |
| 77 | 2026-10-15 21:25:07 | Lector ciego OAI-079 tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-079-tramo2.md` | `1d339addd3de` |
| 78 | 2026-10-15 21:25:18 | Lector ciego OAI-079 tramo 3 | lector ciego | claude-fable-5-1 | `informes/oai-079-tramo3.md` | `567180e6d703` |
| 79 | 2026-10-15 21:25:29 | Lector ciego OAI-079 tramo 4 | lector ciego | claude-fable-5-1 | `informes/oai-079-tramo4.md` | `5b053f2add6d` |
| 80 | 2026-10-15 21:25:40 | Lector ciego OAI-079 tramo 5 | lector ciego | claude-fable-5-1 | `informes/oai-079-tramo5.md` | `55adcfb4eb0d` |
| 81 | 2026-10-15 21:25:53 | Lector ciego OAI-079 tramo 6 | lector ciego | claude-fable-5-1 | `informes/oai-079-tramo6.md` | `0ae1116addb6` |
| 82 | 2026-10-15 21:26:06 | Lector ciego OAI-078 tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-078-tramo1.md` | `9fe0f2e366fe` |
| 83 | 2026-10-15 21:26:17 | Lector ciego OAI-078 tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-078-tramo2.md` | `d1fea10e2674` |
| 84 | 2026-10-15 21:26:28 | Lector ciego OAI-078 tramo 3 | lector ciego | claude-fable-5-1 | `informes/oai-078-tramo3.md` | `15dce352d158` |
| 85 | 2026-10-15 21:26:39 | Lector ciego OAI-078 tramo 4 | lector ciego | claude-fable-5-1 | `informes/oai-078-tramo4.md` | `e24fa738e036` |
| 86 | 2026-10-15 21:26:52 | Lector ciego OAI-078 tramo 5 | lector ciego | claude-fable-5-1 | `informes/oai-078-tramo5.md` | `3b276755b7e8` |
| 87 | 2026-10-15 21:27:08 | Literatura OAI-079/078 | literatura (con web) | claude-fable-5-1 | `informes/oai-079-078-literatura.md` | `9b9390cd5ae5` |
| 88 | 2026-10-16 11:14:59 | Lector ciego OAI-080-1 tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-080-1-tramo1.md` | `add5b15a1189` |
| 89 | 2026-10-16 11:15:13 | Lector ciego OAI-080-1 tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-080-1-tramo2.md` | `ba89f4f4a08c` |
| 90 | 2026-10-16 11:15:31 | Lector ciego OAI-080-1 tramo 3 | lector ciego | claude-fable-5-1 | `informes/oai-080-1-tramo3.md` | `ab75a44af771` |
| 91 | 2026-10-16 11:15:50 | Lector ciego OAI-080-2 tramo 1 | lector ciego | claude-fable-5-1 | `informes/oai-080-2-tramo1.md` | `7b542500b6cb` |
| 92 | 2026-10-16 11:16:08 | Lector ciego OAI-080-2 tramo 2 | lector ciego | claude-fable-5-1 | `informes/oai-080-2-tramo2.md` | `5f1f532a13ed` |
| 93 | 2026-10-16 11:16:25 | Lector ciego OAI-080-2 tramo 3 | lector ciego | claude-fable-5-1 | `informes/oai-080-2-tramo3.md` | `0889f753de97` |
| 94 | 2026-10-16 11:16:47 | Lector ciego OAI-080-2 tramo 4 | lector ciego | claude-fable-5-1 | `informes/oai-080-2-tramo4.md` | `7f335a6657ae` |
| 95 | 2026-10-16 11:17:09 | Literatura OAI-080 | literatura (con web) | claude-fable-5-1 | `informes/oai-080-literatura.md` | `56fe259d14a4` |

Total: 95 lanzamientos.
