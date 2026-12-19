---
status: pending
tags: []
  [
    Fasciola_hepatica,
    Trematoda,
    Liver_fluke,
    Fascioliasis,
    Zoonotic_disease,
    Operculated_egg,
    Metacercaria,
    Triclabendazole,
    Liver_rot,
  ]
subject: Microbiology
topic: Trematodes
up: 304
---

# Fasciola Hepatica

### Classification and General Information

- **Phylum:** `Platyhelminths (Flatworms)
- **Class:** `Trematoda (Flukes)
- **Common Name:** Common liver fluke or `Sheep liver fluke
- **Habitat:** Adult worms reside in the `liver and `bile duct
- **Disease Caused:** [[Fascioliasis]]

### Epidemiology

- **Global Distribution:** Cosmopolitan `zoonotic disease with a worldwide prevalence of approximately 17 million cases. Particularly endemic in sheep-raising countries (South America, Europe, Africa, Australia, and the Far East).
- **In India:** Human `fascioliasis` is extremely uncommon. Rare cases are reported mainly from North and Northeastern India (Assam, Uttar Pradesh, Bihar), Mumbai, and Vellore. Animal studies indicate `Fasciola gigantica is more prevalent in India than _Fasciola hepatica_.

### Morphology

#### Adult Worm

- **Shape & Size:** Large, fleshy, and leaf-shaped. Measures approximately 30 mm in length and 15 mm in breadth.
- **Anterior End:** Broad and prolonged into a distinctive conical projection known as the `cephalic cone (shoulder).
- **Suckers:** Possesses an `oral sucker and a `ventral sucker, which are widely separated from each other.
- **Internal Anatomy:** The intestinal caeca bear prominent lateral branches.

#### Eggs

- **Size:** Large (130–150 µm × 60–90 µm).
- **Appearance:** `Operculated eggs that are unembryonated when passed and bile-stained.
- **Diagnostic Note:** The eggs are morphologically indistinguishable from those of [[Fasciolopsis buski]].

#### Larval Stages

- Exists in several stages during its developmental cycle: `Miracidium, `Sporocyst, `Redia, `Cercaria, and `Metacercaria.
- **Infective Stage:** The `metacercaria` is the infective form for man and other definitive hosts.

> **Mnemonic for Larval Stages in Order:**
> **M**any **S**nails **R**uin **C**abbage **M**eals
> (`Miracidium` → `Sporocyst` → `Redia` → `Cercaria` → `Metacercaria`)

> [!warning] Diagram Alert
> schematic diagram of adult worm of fasciola hepatica showing cephalic cone well separated suckers and branched intestinal caeca

---

### Life Cycle

- **Definitive Host:** `Sheep (principal host), `goat, `cattle. `Humans act as an accidental definitive host.
- **Intermediate Hosts (Two required):**
  1.  **First Intermediate Host:** `Freshwater snail (Genus: _Lymnaea_)
  2.  **Second Intermediate Host:** `Aquatic plant (e.g., watercress)
- **Mode of Transmission:** Humans acquire the infection by the ingestion of raw, unwashed aquatic plants harboring encysted `metacercariae.

> [!warning] Diagram Alert
> life cycle of fasciola hepatica depicting definitive host sheep or human releasing eggs intermediate host snail and infective metacercariae on aquatic plants

---

### Pathogenesis and Clinical Features

The incubation period varies from days to a few months. The disease progresses in two main phases:

#### 1. Acute Phase

- Develops during metacercarial migration (1–2 weeks post-infection).
- **Clinical signs include:**
  - [[Fever]]
  - `Right-upper-quadrant pain
  - `Hepatomegaly
  - `Peripheral blood eosinophilia
- [[Computed Tomographyscan|Computed tomography]] (CT scan) of the liver may display characteristic migratory tracks.

#### 2. Chronic Phase

- Caused by the `adult worm lodging in the biliary system.
- **Pathological changes:**
  - Inflammation of the `liver parenchyma with the formation of multiple subcapsular abscesses (a condition referred to as `liver rot).
  - Mechanical obstruction of the `bile duct` and dilatation of the `biliary tract.
  - Can progress to `biliary cirrhosis.
- _Key difference from other liver flukes:_ There is **no** associated risk of `liver malignancy (cholangiocarcinoma).

> **Mnemonic for Fascioliasis Clinical Features:**
> **LIVER**
> **L**iver rot (multiple subcapsular abscesses)
> **I**nflammation of biliary tract
> **V**ague to severe `right-upper-quadrant pain`
> **E**osinophilia (peripheral blood)
> **R**adiological migratory tracks on CT

---

### Laboratory Diagnosis

- **Stool Microscopy:**
  - Detects the large, `operculated eggs`.
  - _Limitation:_ Not highly useful in the acute phase due to low worm burden.
  - _Concentration techniques:_ Sedimentation methods are recommended. `Floatation methods are **not** useful for these heavy eggs.
- **Antibody Detection:** Tests like [[Enzyme-linked immunosorbent assay]] (ELISA), `Countercurrent immunoelectrophoresis (CIEP), and `Western blot are used.
- **Molecular Tests:** DNA probe and [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) allow for definitive identification.
- **Imaging Methods:** [[Ultrasonography]] (USG), `Computed tomography`(CT scan), and[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (MRI) detect lesions, migratory tracks, and abscesses in the liver.
- **Blood Profile:** Pronounced `peripheral blood eosinophilia`.

---

### Comparative Morphology: _Fasciola hepatica_ vs. _Fasciolopsis buski_

| Properties           | _Fasciola hepatica_ (Liver fluke)                     | _Fasciolopsis buski_ (Intestinal fluke) |
| :------------------- | :---------------------------------------------------- | :-------------------------------------- |
| **Size**             | Smaller (approx. 3 cm)                                | Bigger (2–7.5 cm)                       |
| **Anterior end**     | Bears a distinct `cephalic cone` (shoulder)           | Does not have a `cephalic cone`         |
| **Suckers**          | `Oral sucker` and `ventral sucker` are well separated | Lie close to each other                 |
| **Intestinal caeca** | Bear lateral branches                                 | Do not have lateral branches            |

---

### Treatment and Prevention

#### Treatment

- **Drug of Choice:** `Triclabendazole (10 mg/kg given once).
- **Alternative Drugs:** Bithionol and [[Praziquantel]].

#### Prevention

- Avoid consumption of raw `aquatic plants` and ensure proper cleaning before use.
- Implementing `snail control measures.
- Public health education and prompt treatment of infected individuals.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
        nav += "** &emsp; | &emsp; **";

        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }

        nav += "**";
        dv.paragraph(nav);

    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
