# Catálogo de Campos y Valores — Cell Inventory

> **Módulo**: Sites Inventory / Cell Inventory  
> **Formato**: Markdown compacto optimizado para consumo por LLM / IA (baja huella de tokens, ~3k tokens).  
> **Estadísticas**: 10 catálogos | 440 registros totales.

---

## Resumen y Mapeo de Catálogos con la UI

| # | Catálogo | Clave / Campo BD | Columna UI | Filtro Header | Registros | Rango IDs |
|:---:|---|---|---|:---:|---:|:---:|
| 1 | Tecnología | `tecnologia` | Tecnología | Sí | 6 | 1 - 10 |
| 2 | Subtipo de EBC | `subtipo_ebc` | Subtipo de EBC | Sí | 7 | 1 - 7 |
| 3 | Banda de Frecuencia | `banda_frecuencia` | Banda Frecuencia | Sí | 12 | 1 - 12 |
| 4 | Portadora | `portadora` | Número Portadora | No | 16 | 1 - 17 |
| 5 | Modelo Jumper | `modelo_jumper` | Modelo Jumper | No | 18 | 1 - 18 |
| 6 | Modelo Equipo | `modelo_equipo` | Modelo Equipo | No | 36 | 1 - 37 |
| 7 | Modelo Antena | `modelo_antena` | Modelo Antena | No | 133 | 1 - 133 |
| 8 | Controlador | `controlador` | Controlador | No | 181 | 1 - 193 |
| 9 | Proveedor Antena | `proveedor_antenas` | Vendor Antena | No | 25 | 1 - 25 |
| 10 | Tipo de Antena | `tipo_antenas` | Tipo Antena | No | 6 | 1 - 6 |

### Campos de Cell Inventory Vinculados a Otros Catálogos
- `propietario_servicio`: Vinculado al catálogo maestro de propietarios (`catalogo_selectores_formulario_codigos_unicos.md` > Hoja Propietarios).
- `departamento`, `provincia`, `distrito`: Ubicación geográfica estándar (Ubigeo Perú).
- `vendor_equipo`: Marcas/fabricantes de hardware móvil (Huawei, Ericsson, Nokia, ZTE, etc.).
- `vendor_antena`: Vinculado al catálogo `proveedor_antenas` (ver catálogo 9).
- `tipo_antena`: Vinculado al catálogo `tipo_antenas` (ver catálogo 10).

---

## Detalle de Catálogos

### 1. Tecnología (`tecnologia`)
- **Columna UI**: Tecnología
- **Descripción**: Tecnologías de red móvil soportadas.
- **Total registros**: 6

| Id | Valor |
|---|---|
| 1 | 1X |
| 6 | GSM |
| 7 | UMTS |
| 8 | LTE |
| 9 | CAMBIUM |
| 10 | NR |

### 2. Subtipo de EBC (`subtipo_ebc`)
- **Columna UI**: Subtipo de EBC
- **Descripción**: Clasificación de estación base celular (Macro, Micro, Small-Cell, etc.).
- **Total registros**: 7

| Id | Valor |
|---|---|
| 1 | MACRO-CELDA |
| 2 | SMALL-CELL |
| 3 | FEMTO-CELDA |
| 4 | LAMP-SITE |
| 5 | PICO-CELDA |
| 6 | MICRO-CELDA |
| 7 | NANO-CELDA |

### 3. Banda de Frecuencia (`banda_frecuencia`)
- **Columna UI**: Banda Frecuencia
- **Descripción**: Bandas de espectro radioeléctrico en MHz.
- **Total registros**: 12

| Id | Valor |
|---|---|
| 1 | 850 |
| 2 | 1900 |
| 3 | 2100 |
| 4 | 900 |
| 5 | 1900-E |
| 6 | 700 |
| 7 | 2600 |
| 8 | 2100-E |
| 9 | 700-E |
| 10 | 3500 |
| 11 | 2484 |
| 12 | 3600 |

### 4. Portadora (`portadora`)
- **Columna UI**: Número Portadora
- **Descripción**: Identificadores de portadoras / canales lógicos.
- **Total registros**: 16

| Id | Valor |
|---|---|
| 1 | C1 |
| 2 | C2 |
| 3 | C3 |
| 4 | C4 |
| 5 | L1 |
| 6 | L2 |
| 7 | L3 |
| 8 | C5 |
| 10 | L1-E |
| 11 | C1-E |
| 12 | L2-E |
| 13 | L4 |
| 14 | L5 |
| 15 | B2-6 |
| 16 | L5-E |
| 17 | N1 |

### 5. Modelo Jumper (`modelo_jumper`)
- **Columna UI**: Modelo Jumper
- **Descripción**: Modelos y especificaciones de jumpers coaxiales.
- **Total registros**: 18

| Id | Valor |
|---|---|
| 1 | SCF12-50J |
| 2 | LCF78-50JFNA-A0 |
| 3 | FSJ4-50B |
| 4 | LDF5-50A |
| 5 | FC-120003 |
| 6 | 04130066 RJ JUMPER CABLE |
| 7 | FLEXLINE |
| 8 | RF 50 1/2'' |
| 9 | RF 50 7/8'' |
| 10 | HCAAY-20-12(1/2'') |
| 11 | HCTAYZ-50-22(7/8'') |
| 12 | EC4-50 |
| 13 | EC5-50A |
| 14 | HPL 50-1/2SF |
| 15 | HCAAY(Z)-50-12-(1/2''L) |
| 16 | HCTAY(Z)-50-22(7/8'') |
| 17 | 2 X N-Type Female |
| 18 | NA |

### 6. Modelo Equipo (`modelo_equipo`)
- **Columna UI**: Modelo Equipo
- **Descripción**: Modelos de equipos base / BBU / BTS / NodeB.
- **Total registros**: 36

| Id | Valor |
|---|---|
| 1 | Flexi EDGE |
| 2 | FLEXI WCDMA |
| 3 | FLEXI MULTIRADIO BTS |
| 4 | FLEXI MULTIRADIO 10 BTS |
| 6 | DBS3900 NodeB |
| 7 | DBS3900 LTE |
| 8 | RBS 6601 |
| 9 | FLEXI 10 MULTIRADIO BASE STATION |
| 10 | BTS3900E |
| 11 | BTS3911E |
| 12 | BTS3902E |
| 13 | FLEXI LITE BASE STATION |
| 14 | FLEXI ZONE MICRO/PICO BTS |
| 15 | RBTSi |
| 16 | VBTSi |
| 17 | RRU3262 |
| 18 | FLEXI ZONE INDOOR PICO BTS |
| 19 | RADIO 2203 |
| 20 | RBS 6501 |
| 21 | RBS 6502 |
| 22 | Flexi Zone Micro BTS |
| 23 | CWS-3050-5 |
| 24 | CWS-3050-28 |
| 25 | AirScale Dual RRH 4T4R B25/66 320W (AHFIB) |
| 26 | PMP 450 ACCESS POINT |
| 27 | BBU5900 |
| 28 | ZXSDR B8902 |
| 29 | BB6620 |
| 30 | BB6631 |
| 31 | BB5216 |
| 32 | BB6630 |
| 33 | FSMF |
| 34 | ASIA |
| 35 | ASIB |
| 36 | BBU3900 |
| 37 | BBU3910 |

### 7. Modelo Antena (`modelo_antena`)
- **Columna UI**: Modelo Antena
- **Descripción**: Modelos de antenas celulares de radiodifusión.
- **Total registros**: 133

| Id | Valor |
|---|---|
| 1 | ATR451714 |
| 2 | BXD-63606380CF |
| 3 | C-BXD-65806580-M |
| 4 | C-BXH-65406540-M-FP |
| 5 | C-TBH-65806580-X-FP |
| 6 | C-TBW-65806580-X |
| 7 | C-TBW-65606560-X-FP-A |
| 8 | DBXCP-6565C-VTM |
| 9 | DBXLH-6565C-VTM |
| 10 | HWXX-6516DS1-VTM |
| 11 | MPQ-ODV065R12B15K |
| 12 | ODP-065R12B14K |
| 13 | ODP-065R12B14K0606 |
| 14 | ODV-065R18B18K |
| 15 | ODV-065R18EK |
| 16 | ODV-065R18EKK-G |
| 17 | ODV-065R18EKK-G V2 |
| 18 | ODV-065R18J18J |
| 19 | OOA-360V06N0-4 |
| 20 | ODV-065R18EK-G |
| 21 | DB586-XC |
| 22 | 742266/APXX 17/19-880/1900/065 DAT |
| 23 | MY-DTBSS-0819651719 |
| 24 | TGA D3-800TV |
| 25 | C-BXA-80033-8-M |
| 26 | C-BXA-80065/8-M |
| 27 | TBXLHA-6565B-VTM |
| 28 | ODP-065R18BV |
| 29 | ODP-065R18BV/18KV |
| 30 | ODV2-065R18K-G |
| 31 | ODV-065R14E17K-G |
| 32 | ODV-065R17E-G |
| 33 | ODV-065R17EKJJ-G |
| 34 | MY-DTBS-086518 |
| 35 | R2V4PX310R |
| 36 | C-BXQ-171065-8-M |
| 37 | CV3PX308R1 |
| 38 | AAU3910 |
| 39 | LBX-3319DS-T0M |
| 40 | APX15CV-15PVB-C |
| 41 | MPQ-ODV065R15B18K |
| 42 | ADU451602 |
| 43 | ODV-065R18K |
| 44 | C-BXA-185065/8-M |
| 45 | MY-DTBS-196518 |
| 46 | 800 10305 |
| 47 | IWH-090V08N0 |
| 48 | ODV-032R20E-G |
| 49 | C-TBH-65606580-X |
| 50 | HBX-6516DS-VTM |
| 51 | ODV-032R18E-G |
| 52 | ODP-065R17BV |
| 53 | 7271.03 |
| 54 | BXA-80090/8 |
| 55 | ODP-065R18KV |
| 56 | HBXX-6516DS-VTM |
| 57 | R2V4PX306R |
| 58 | ODI-065R16NB17JJJ-G |
| 59 | ODD2-033R17N20K-BR |
| 60 | APE4518R16 |
| 61 | ASI4517R1 |
| 62 | C-BXH-65406540BF |
| 63 | MJS-ODV065R16MKKK |
| 64 | ODP-065R12M14J-G |
| 65 | R2V4PX308R |
| 66 | JAH3-65C-R3 |
| 67 | NH360QS-G-F0M |
| 68 | APE4518R20v06 |
| 69 | ASI4518R10v06 |
| 70 | DBXLH-9090C-VTM |
| 71 | IWH-090VR08NT |
| 72 | ODP-065R12M14JJ-G |
| 73 | RVVPX303.6F12R2 |
| 74 | 7752 |
| 75 | MY-DTBS-089016 |
| 76 | ODP-090R16BV/17KV |
| 77 | OV-824-896-360-11I-0F |
| 78 | S-Wave 0609-65-15DV15-F |
| 79 | DB856DG65EXY |
| 80 | MY-DTBS-083320 |
| 81 | 80010235 |
| 82 | AMB452200v06 |
| 83 | 2UNPX206.12R2 |
| 84 | ODI-065R16MM18JJJ02-TP |
| 85 | ASI4517R3v06 |
| 86 | ATR4518R6V06 |
| 87 | NNH4-65C-R6-V2 |
| 88 | ADU4517R6V06 |
| 89 | ODI2-065R16M17JJ02-GQ |
| 90 | IXD-360V03NN(05) |
| 91 | ODI2-065R16MJJ02-GQ V1 |
| 92 | PM-AS-OOA-360V06NMK-ND |
| 93 | ODI-065R16MM18JJJ-GQ |
| 94 | NH360QM-D-2XR |
| 95 | ASI4518R10 |
| 96 | C030045D901A |
| 97 | AQU4518R24 |
| 98 | AOXVBLL06 43-A-A20 |
| 99 | ANDREW LBX-3319D5-TOM |
| 100 | ODI2-065R16MJJ02-Q V2 |
| 101 | ACE TECH SXH2WL4WH-16_17-65_65-IVT-R2 |
| 102 | C-CMO-72275335 |
| 103 | CCX-6515DS-VTM |
| 104 | ZDAQJ800-8 |
| 105 | TQJ-D708007DT3 |
| 106 | AS1180481 |
| 107 | TTB-609012-172712-172712D-65FT0V1 |
| 108 | 2RR2VV-33C-R4 |
| 109 | 2G4WD-21A |
| 110 | ASI4517R3v18 |
| 111 | PR-2M1F6PX360-11-A01 |
| 112 | 2G2WC-21 |
| 113 | A04220PA01v06 |
| 114 | AAU5636w |
| 115 | AAU5336w |
| 116 | AAU5726e |
| 117 | A08260PD05v06 |
| 118 | ODI2-065R15M18J-GQ |
| 119 | ODHI-32R18JJ65R16M-GQ |
| 120 | ODI-065R12M15JJJ02-GQ V1 |
| 121 | RRZZ-33D-R4 |
| 122 | A04220PA02v06 |
| 123 | AAU5942 |
| 124 | NH360QS |
| 125 | NH360OS |
| 126 | RRVV-65A-R4VB |
| 127 | ODI-065R12M15JJJ02-GQ |
| 128 | AAU5366 |
| 129 | 5UPX0805F |
| 130 | HLSNM-1003-150B |
| 131 | ATR4518R25v06 |
| 132 | ESBANT2R4Y65M |
| 133 | AAU5356 |

### 8. Controlador (`controlador`)
- **Columna UI**: Controlador
- **Descripción**: Controladores de red celular (BSC para 2G/GSM, RNC para 3G/UMTS).
- **Total registros**: 181

> [!WARNING]
> **Valores con IDs duplicados en base de datos**: Los siguientes nombres están asignados a múltiples IDs (posibles duplicados históricos o por vendor/región). En consultas inversas (nombre -> ID), verificar cuál ID corresponde al registro:
> - `BEAQP10` → IDs: `134, 153`
> - `BEAQP11` → IDs: `135, 154`
> - `BETRU17` → IDs: `125, 151`
> - `BETRU18` → IDs: `118, 152`
> - `BSC01HLV` → IDs: `77, 175`
> - `BSC01HTR` → IDs: `1, 149`
> - `BSC01NLV` → IDs: `80, 83`
> - `BSC02HTR` → IDs: `2, 150`
> - `BSC03HLV` → IDs: `3, 155`
> - `BSC04HLV` → IDs: `76, 156`
> - `RNC01IPTELV` → IDs: `162, 163`
> - `RNC01IPTHAQ` → IDs: `164, 173`
> - `RNC01IPTHLV` → IDs: `160, 161`
> - `RNC01IPTHTR` → IDs: `158, 159`
> - `RNC04NLV` → IDs: `88, 92`
> - `RNC08HLV` → IDs: `5, 100`

| Id | Valor |
|---|---|
| 1 | BSC01HTR |
| 2 | BSC02HTR |
| 3 | BSC03HLV |
| 4 | RNC01HIQ |
| 5 | RNC08HLV |
| 6 | RNCAQP01 |
| 7 | RNCAQP02 |
| 8 | RNCAQP03 |
| 9 | RNCLV01 |
| 10 | RNCTRU01 |
| 11 | RNCTRU03 |
| 12 | RNCTRU04 |
| 13 | RNCTRU05 |
| 14 | RNCLV02 |
| 15 | RNCAQP04 |
| 16 | RNCTRU06 |
| 17 | RNC01HTR |
| 18 | RNC02HTR |
| 19 | RNC03HTR |
| 20 | RNC04HTR |
| 24 | BEIQU01 |
| 25 | BETRU01 |
| 26 | BETRU02 |
| 27 | BETRU03 |
| 28 | BETRU04 |
| 29 | BETRU05 |
| 30 | BETRU06 |
| 31 | BETRU07 |
| 32 | BETRU08 |
| 33 | BETRU09 |
| 34 | BETRU10 |
| 35 | BETRU11 |
| 36 | BETRU12 |
| 37 | BETRU13 |
| 38 | BETRU14 |
| 39 | BETRU15 |
| 40 | BETRU16 |
| 41 | RNC01ETR |
| 42 | RNC02ETR |
| 43 | RNC03ETR |
| 44 | RNC04ETR |
| 45 | RNC05ETR |
| 46 | RNC06ETR |
| 47 | RNC07ETR |
| 48 | RNC08ETR |
| 49 | RNC09ETR |
| 50 | BSCAQP01 |
| 51 | BSCAQP02 |
| 52 | BSCAQP03 |
| 53 | BSCAQP04 |
| 54 | BSCAQP05 |
| 55 | BSCAQP06 |
| 56 | BSCAQP07 |
| 57 | BSCAQP08 |
| 58 | BSCAQP09 |
| 59 | BSCVIC01 |
| 60 | BSCVIC02 |
| 61 | BSCVIC03 |
| 62 | BSCVIC04 |
| 63 | BSCMAG01 |
| 64 | BSCMAG02 |
| 65 | BSCMAG03 |
| 66 | RNC01EAQP |
| 67 | RNC02EAQP |
| 68 | RNC03EAQP |
| 69 | RNC04EAQP |
| 70 | RNC05EAQP |
| 71 | RNC01ELV |
| 72 | RNC02ELV |
| 73 | RNC03HLV |
| 75 | RNC04HLV |
| 76 | BSC04HLV |
| 77 | BSC01HLV |
| 78 | BSC02HLV |
| 79 | BSC01HMA |
| 80 | BSC01NLV |
| 81 | BSC02NMA |
| 82 | BSC03NMA |
| 83 | BSC01NLV |
| 84 | BSC02NLV |
| 85 | BSC03NLV |
| 86 | RNC02NMA |
| 87 | RNC03NMA |
| 88 | RNC04NLV |
| 89 | RNC05NMA |
| 90 | RNC02NLV |
| 91 | RNC03NLV |
| 92 | RNC04NLV |
| 93 | RNC01NSI |
| 94 | RNC02NSI |
| 95 | RNC03NSI |
| 96 | RNC04NSI |
| 98 | RNC06HLV |
| 99 | RNC07HLV |
| 100 | RNC08HLV |
| 101 | BSC01ILV |
| 102 | BSC01HSI |
| 103 | RNC01CLV |
| 104 | RNC03ELV |
| 105 | BSCVNL1 |
| 106 | BSCVNL3 |
| 107 | RNC05NSI |
| 108 | BSCVNL2 |
| 109 | BSCVNL4 |
| 110 | BSCVNL5 |
| 111 | RNC06EAQP |
| 112 | RNC04ELV |
| 113 | BETRU20 |
| 114 | BSCVIC05 |
| 115 | RNCTRU07 |
| 116 | RNCTRU09 |
| 117 | RNCAQP05 |
| 118 | BETRU18 |
| 119 | RNCTRU02 |
| 120 | BEVIC01 |
| 121 | BEVIC02 |
| 122 | BEVIC03 |
| 123 | BEVIC05 |
| 125 | BETRU17 |
| 126 | BETRU19 |
| 127 | BSCAQP11 |
| 128 | LV01H |
| 129 | RNCTRU08 |
| 130 | BSCVNL6 |
| 131 | BSCVNL7 |
| 132 | RNC01PSI |
| 134 | BEAQP10 |
| 135 | BEAQP11 |
| 136 | BEVIC06 |
| 137 | RNCAQP06 |
| 138 | RNCLV03 |
| 139 | RNC05NLV |
| 140 | RNC06NLV |
| 142 | AN404G |
| 143 | HN839G |
| 144 | BSC6900 |
| 145 | RNCLV04 |
| 146 | RNC06NMA |
| 147 | RNC07NMA |
| 148 | RNCTRU10 |
| 149 | BSC01HTR |
| 150 | BSC02HTR |
| 151 | BETRU17 |
| 152 | BETRU18 |
| 153 | BEAQP10 |
| 154 | BEAQP11 |
| 155 | BSC03HLV |
| 156 | BSC04HLV |
| 157 | RNCANDESAT01 |
| 158 | RNC01IPTHTR |
| 159 | RNC01IPTHTR |
| 160 | RNC01IPTHLV |
| 161 | RNC01IPTHLV |
| 162 | RNC01IPTELV |
| 163 | RNC01IPTELV |
| 164 | RNC01IPTHAQ |
| 165 | BSC1ELV |
| 166 | BAS BSC6000 |
| 167 | Lima BSC6900 |
| 168 | LV02H |
| 173 | RNC01IPTHAQ |
| 174 | BSC07HLV |
| 175 | BSC01HLV |
| 176 | RNC06HLV_LIMA |
| 177 | BSC10HLV |
| 178 | BSC16HTR |
| 179 | BSC17HTR |
| 180 | BSC18HTR |
| 181 | BSC19HTR |
| 182 | BSC12HSI |
| 183 | RNC20HTR |
| 184 | RNC15HSI |
| 185 | BSC02HAR |
| 186 | BSC01HAR |
| 187 | RNC03HAR |
| 188 | RNC21HTR |
| 189 | BSC11HSI |
| 190 | BSC13HSI |
| 191 | BSC14HSI |
| 192 | BSC09HLV |
| 193 | BSC05HLV |

### 9. Proveedor de Antenas (`proveedor_antenas`)
- **Columna UI / Campo BD**: Vendor Antena (`vendor_antena` / `proveedor_antena_id`)
- **Descripción**: Fabricantes y proveedores homologados de antenas de RF.
- **Total registros**: 25

| Id | Valor |
|---|---|
| 1 | AGISSON |
| 2 | AMPHENOL |
| 3 | AMPHENOL ANTEL |
| 4 | AMPHENOL ANTENNA SOLUTIONS |
| 5 | ANDREW |
| 6 | ARGUS |
| 7 | COMBA |
| 8 | COMMSCOPE |
| 9 | KATHREIN |
| 10 | MOYANO |
| 11 | RYMSA |
| 12 | ANTEL |
| 13 | HUAWEI |
| 14 | RFS |
| 15 | ALLGON |
| 16 | DUALPOL® |
| 17 | POWERWAVE |
| 18 | ROSENBERGER |
| 19 | ZDA |
| 20 | ERICSSON |
| 21 | CAMBIUM NETWORKS |
| 22 | TONGYU |
| 23 | ACE TECH |
| 24 | PROSE Technologies |
| 25 | ESB |

### 10. Tipo de Antenas (`tipo_antenas`)
- **Columna UI / Campo BD**: Tipo Antena (`tipo_antena` / `tipo_antena_id`)
- **Descripción**: Clasificación geométrica y de patrón de radiación de las antenas.
- **Total registros**: 6

| Id | Valor |
|---|---|
| 1 | SECTORIAL X/Y/Z |
| 2 | OMNIDIRECCIONAL |
| 3 | QUASI OMNIDIRECCIONAL |
| 4 | INDOOR |
| 5 | MULTIBEAM |
| 6 | ACCESS POINT SECTOR |
