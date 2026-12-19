---
status: pending
tags: []
  [
    Manganese,
    transmanganin,
    arginase,
    pyruvate_carboxylase,
    mitochondrial_superoxide_dismutase,
    glycosyl_transferases,
    Parkinsonism,
    ALA_synthase,
  ]
subject: Biochemistry
topic: Minerals
up: 686
---

# Manganese

### Body Content and Distribution

The total body content of `Manganese (Mn) in an adult is extremely small, amounting to approximately 15 to 20 mg.

- **Tissue Distribution:** The maximum concentration is found in the `liver (about 1.5 ppm) and the `kidneys.
- **Cellular Distribution:** Within individual cells, manganese is predominantly localized in the nucleus, where it is tightly complexed with [[nucleic acids]].

### Dietary Sources and Daily Requirement

- **Daily Requirement:** The exact physiological requirement is not strictly defined, but an intake of **2 to 9 mg/day** (average 5-6 mg/day) is recommended for an adult.
- **Dietary Sources:**
  - _Rich Sources:_ Tea leaves are exceptionally rich in manganese. `Nuts, [[whole grains]], `cereals, and `leafy vegetables are also excellent plant-based sources.
  - _Animal Sources:_ `Meat, particularly organ meats like liver and kidney, provide sufficient manganese to meet daily needs.

### Absorption, Transport, and Excretion

- **Absorption:** Only about 3% to 4% of ingested dietary manganese is absorbed in the small intestine. Its absorption is competitively inhibited by the presence of dietary [[iron]], [[calcium]], and [[phosphorus]].
- **Transport in Blood:** The normal blood concentration is roughly 4 to 20 Âµg/100 mL.
  - In the plasma, it is transported tightly bound to a specific carrier transport protein known as transmanganin (a `beta-1-globulin).
  - Within the blood, it is also concentrated in [[Red Cells|erythrocytes]] (RBCs) in combination with several [[porphyrins]].
- **Excretion:** Because it is heavily protein-bound in plasma, very little manganese is excreted by the kidneys in urine. Instead, it is excreted rapidly into the [[bile]] and pancreatic secretions, ultimately leaving the body via the feces.

> [!warning] Diagram Alert
> Flowchart showing the intestinal absorption of manganese, its transport in blood bound to transmanganin, and its primary excretion pathway through bile into feces

### Biochemical Functions and Role in Metabolism

Manganese acts as a crucial cofactor or structural activator for numerous vital enzymes across multiple metabolic pathways.

**1. Metalloenzymes and Enzyme Activation**
Manganese and magnesium can often replace one another in certain enzyme systems. However, manganese is specifically required for or activates the following key enzymes:

| Enzyme                                              | Metabolic Pathway / Function                                                            |
| :-------------------------------------------------- | :-------------------------------------------------------------------------------------- |
| **`Arginase**                                       | Cleaves arginine to form urea in the [[Urea cycle]]                                     |
| **`Pyruvate carboxylase**                           | Gluconeogenesis (also requires [[Vitamin B7\|biotin]])                                  |
| **[[Isocitrate dehydrogenase]]**                    | Oxidative decarboxylation in the [[Citric acid cycle]]                                  |
| **`Mitochondrial superoxide dismutase** (Mn-SOD)    | `Free radical scavenging inside the mitochondria                                        |
| **`Glycosyl transferases**                          | Synthesis of [[glycoproteins]] and [[Mucopolysaccharides#Proteoglycans\|proteoglycans]] |
| **`Phosphoglucomutase**                             | Glycogen metabolism                                                                     |
| **[[Inhibitors of RNA Synthesis\|RNA polymerase]]** | Transcription and protein biosynthesis                                                  |
| **[[Hexokinase]]** & **`Enolase**                   | Glycolysis                                                                              |

> **Mnemonic for Manganese-dependent Enzymes:**
> **"MAGIC PRO"**
> **M**itochondrial SOD
> **A**rginase
> **G**lycosyl transferase
> **I**socitrate dehydrogenase
> **C**holinesterase
> **P**yruvate carboxylase
> **R**NA polymerase
> **O**xidase (Cytochrome oxidase components)

**2. Bone and Connective Tissue Formation**
By activating `glycosyl transferases`, manganese is integral to the synthesis of [[chondroitin sulfate]] and other [[mucopolysaccharides]] forming the organic matrix of bone and cartilage.

**3. Hematopoiesis and Porphyrin Synthesis**
Manganese participates in the activity of delta-ALA synthase ([[ALA synthase]]), which is the rate-limiting enzyme in `porphyrin and [[hemoglobin]] synthesis.

**4. Lipid and Carbohydrate Metabolism**
Manganese exhibits a lipotropic effect, stimulating `fatty acid and [[cholesterol]] biosynthesis. It also inhibits lipid peroxidation.

**5. Additional Roles**
It is required for normal reproductive functions, normal functioning of the nervous system, and works synergistically with [[Vitamin K|vitamin K]] in the formation of `prothrombin.

### Deficiency Manifestations

Because manganese is widely distributed in plant and animal foods, isolated dietary deficiency is exceedingly rare in humans. Most deficiency data comes from animal studies:

- **Skeletal Deformities:** Impaired generation of `chondroitin sulfate` leads to abnormal organic matrix in bones/cartilages. In chicks, this causes **perosis** (slipping of the gastrocnemius tendon).
- **Reproductive Failure:** Sterility, testicular degeneration, and disturbance of estrous cycles.
- **Metabolic Defects:** Accumulation of fat in the liver, increased [[alkaline phosphatase]] activity, and diminished activity of pancreatic beta-cells leading to low [[insulin]] production.

### Toxicity (Manganese Madness)

Manganese toxicity is almost exclusively an occupational hazard (e.g., in miners inhaling manganese dust) rather than a dietary issue.

- **Neurological Impact:** Inhalation poisoning causes profound neurological disturbances. It classically produces psychotic symptoms initially (sometimes called "manganese madness"), which later progress to `Parkinsonism-like symptoms.
- **Clinical Signs:** Patients exhibit shaking, tremors, slowness of movement (bradykinesia), and severe muscle stiffness/rigidity due to toxic accumulation in the basal ganglia.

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
