---
status: pending
tags: []
subject: Pharmacology
topic: Environmental Toxicity, Poisoning And Chelating Agents
up: 1375
---

# Chelating Agents

### Overview of Chelating Agents

Chelating agents are specific pharmacological compounds designed to treat heavy metal poisoning and environmental toxicity. Heavy metals (such as [[lead]], [[arsenic]], [[mercury]], and [[iron]]) exert their toxicity by binding to and inactivating the functional groups (ligands) of essential tissue enzymes, thereby interfering with normal cellular functions. Because these metals cannot be naturally metabolized by the body, they must be actively removed.

> [!warning] Diagram Alert
> Chemical structure of common chelators like Dimercaprol, Succimer, CaNa2EDTA, Penicillamine, Deferoxamine forming coordinate bonds with target metal ions

### Mechanism of Action
*   **Complex Formation:** Chelating agents possess highly reactive electronegative functional groups (such as sulfhydryl `-SH`, amino `-NH2`, or hydroxyl `-OH` groups).
*   **Coordinate Bonding:** These groups donate electrons to the cationic heavy metal ions, effectively trapping them.
*   **Excretion:** The resulting ring-like structure, known as a chelate, is highly stable, non-toxic, and water-soluble, allowing it to be rapidly eliminated from the body via [[Excretion of Drugs#Renal Excretion|renal excretion]].

---

### Key Chelating Agents

#### 1. [[Dimercaprol]] (British Anti-Lewisite / BAL)
*   **Properties:** A dithiol compound initially developed as an antidote against Lewisite (an arsenical chemical warfare agent). 
*   **Indications:** Drug of choice for acute [[arsenic poisoning]] and [[mercury poisoning]]. It is also used in combination with CaNa2EDTA for severe [[lead poisoning]] (especially lead encephalopathy).
*   **Administration:** Given via deep intramuscular injection because it is an oily, painful solution.
*   **Adverse Effects:** Tachycardia, hypertension, nausea, vomiting, and pain at the injection site. It is contraindicated in iron poisoning or cadmium poisoning because the resulting complex is highly toxic.

#### 2. [[Succimer]] (Dimercaptosuccinic acid / DMSA)
*   **Properties:** A water-soluble, orally active analog of dimercaprol.
*   **Indications:** Approved primarily for the treatment of lead poisoning (specifically in pediatric patients with high blood lead levels). Also effective for arsenic poisoning and mercury poisoning.
*   **Advantages:** It is significantly less toxic than dimercaprol and does not redistribute heavy metals to the brain.

#### 3. Calcium Disodium Edetate (CaNa2EDTA)
*   **Properties:** A highly effective chelator that forms stable complexes with several divalent and trivalent metals.
*   **Indications:** The mainstay of treatment for severe lead poisoning. 
*   **Administration:** Administered via intravenous infusion. 
*   **Pharmacological Note:** It must be administered as the calcium salt (`CaNa2EDTA`) rather than the sodium salt (`Na2EDTA`). If `Na2EDTA` is given, it will chelate endogenous calcium, leading to severe, life-threatening [[hypocalcemia]] and tetany. 
*   **Adverse Effects:** The primary risk is nephrotoxicity (e.g., renal tubular necrosis), requiring adequate hydration and monitoring of urine output.

#### 4. Penicillamine ([[D-penicillamine]])
*   **Properties:** A sulfhydryl-containing degradation product of penicillin. 
*   **Indications:** The primary chelator for copper poisoning and the drug of choice for [[Wilson's disease]] (hepatolenticular degeneration due to copper accumulation).
*   **Other Uses:** Also utilized as a disease-modifying antirheumatic drug (DMARD) in the management of severe [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]].
*   **Adverse Effects:** Hypersensitivity reactions, [[proteinuria]], and bone marrow suppression. It should be avoided in patients with a severe penicillin allergy.

#### 5. Deferoxamine (Desferrioxamine) and [[Deferiprone]]
*   **Properties:** Highly specific chelators with a strong affinity for iron. They do not significantly chelate trace essential metals like zinc or [[copper]].
*   **Indications:** 
    *   **Acute toxicity:** Used in acute iron poisoning (e.g., accidental pediatric ingestion of iron supplements).
    *   **Chronic toxicity:** Used for chronic iron overload (e.g., [[hemochromatosis]] or secondary to repeated blood transfusions in thalassemia major).
*   **Administration:** Deferoxamine is given intravenously or intramuscularly. Deferiprone and [[Deferasirox]] are orally active alternatives used for chronic iron overload.

---

### Summary of Heavy Metals and Their Antidotes

| Toxin/Heavy Metal | Primary Chelating Agent / Antidote | Alternative / Adjunct Agent |
| :--- | :--- | :--- |
| **Lead (Pb)** | Calcium disodium edetate (CaNa2EDTA) | Succimer (oral), Dimercaprol (adjunct for encephalopathy) |
| **Arsenic (As)** | Dimercaprol (BAL) | Succimer (DMSA) |
| **Mercury (Hg)** | Dimercaprol (BAL) | Succimer, Unithiol (DMPS) |
| **Copper (Cu)** | Penicillamine | Trientine |
| **Iron (Fe)** | Deferoxamine | Deferiprone, Deferasirox (oral) |

---

### Memory Aids & Mnemonics

**Mnemonic for Matching Metals to Chelators:**
*   **"Lead is EDible"**: Lead → **ED**TA (CaNa2EDTA)
*   **"Arsenic makes you BALd"**: Arsenic → **BAL** (Dimercaprol)
*   **"A Copper Penny"**: Copper → **Peni**cillamine
*   **"Iron is De-FER-red"**: Iron (Fe, Ferrum) → **DeFER**oxamine

**Mnemonic for Dimercaprol Toxicity:**
*   **"BAL causes BP to BALLoon"**: A major adverse effect of Dimercaprol (BAL) is hypertension and tachycardia.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
