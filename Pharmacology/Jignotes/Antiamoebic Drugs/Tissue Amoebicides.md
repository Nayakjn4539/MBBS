---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1187
---

# Tissue Amoebicides

### Tissue Amoebicides (Systemic Amoebicides)

Tissue amoebicides are pharmacological agents that specifically target and eradicate the invasive trophozoite forms of **[[Entamoeba histolytica]]** present in the intestinal wall (causing amoebic dysentery) and extraintestinal tissues (most commonly causing an [[amoebic liver abscess]]). 

> [!warning] Diagram Alert
> Classification of Antiamoebic Drugs based on their site of action, highlighting the systemic circulation, intestinal wall, and liver to demonstrate where tissue amoebicides act against Entamoeba histolytica

#### Classification of Tissue Amoebicides
Depending on their specific sites of action, tissue amoebicides are broadly divided into two major groups:
1. **Mixed Amoebicides** (Active against both systemic and luminal forms):
   * [[Metronidazole]]
   * [[Tinidazole]]
   * [[Secnidazole]]
   * [[Ornidazole]]
2. **Pure Systemic Amoebicides** (Active exclusively against extraintestinal tissue infections, particularly in the liver):
   * [[Chloroquine]]
   * [[Emetine]]
   * [[Dehydroemetine]]

---

### Mixed Amoebicides (Nitroimidazoles)

These are the most widely used agents for both acute amoebic dysentery and extraintestinal amoebiasis. While they act on luminal and systemic forms, their luminal concentration is often insufficient for a complete cure, mandating the subsequent use of a pure luminal amoebicide (like Antiamoebic Drugs or [[Paromomycin]]) to eradicate surviving cysts.

#### 1. Metronidazole (Prototype Drug)
* **Mechanism of Action:** It is a prodrug that is activated by the enzyme **pyruvate:ferredoxin oxidoreductase (PFOR)** found in anaerobic organisms. The reduction of its nitro group generates highly reactive nitro radical anions that damage parasitic DNA, leading to cell death.
* **Pharmacokinetics:** 
  * Orally administered with $\ge$ 80% bioavailability.
  * Distributes extensively throughout body tissues and fluids, including [[cerebrospinal fluid]] (CSF), vaginal fluid, saliva, and [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]].
  * Undergoes hepatic oxidation and glucuronidation. Modulated by [[cytochrome P450]] (CYP) inducers (e.g., Phenobarbital) and inhibitors (e.g., [[Cimetidine]]).
* **Therapeutic Uses:**
  * Drug of choice for amoebic colitis and amoebic liver abscess.
  * Given as 400 mg - 800 mg thrice daily for 7 to 10 days, depending on infection severity.
  * Can be given via slow intravenous infusion for severe cases.
* **Adverse Effects:**
  * **Gastrointestinal:** Nausea, vomiting, anorexia, abdominal pain, and a characteristic **metallic taste**.
  * **Neurological:** Headache, dizziness, insomnia, and rarely [[Inherited Peripheral Neuropathy|peripheral neuropathy]] or convulsions (at very high i.v. doses).
  * **Drug Interactions:** Produces a classical **disulfiram-like reaction** (flushing, tachycardia, nausea) when consumed with alcohol.

#### 2. Tinidazole, Secnidazole, and Ornidazole
* These are newer generation [[nitroimidazoles]]. 
* **Advantages over Metronidazole:** 
  * Longer biological half-life, allowing for single-daily dosing or shorter treatment courses.
  * Better gastrointestinal tolerability.
  * Less severe disulfiram-like reaction.

---

### Pure Systemic Amoebicides 

#### 1. Chloroquine
While primarily known as an antimalarial, it is highly effective against hepatic forms of amoebiasis because it achieves massive concentrations in the liver.
* **Mechanism of Action:** Acts directly on the trophozoites of *Entamoeba histolytica* within the hepatic parenchyma.
* **Therapeutic Uses:** 
  * Specifically used for **amoebic liver abscess**.
  * Typically reserved as an alternative when Metronidazole is contraindicated, intolerable, or fails to resolve the abscess.
  * **Not effective** for [[intestinal amoebiasis]] (as it gets completely absorbed in the upper GI tract) or amoebic brain abscesses.
* **Adverse Effects:** Nausea, vomiting, pruritus, and at prolonged high doses, it risks causing bull's eye maculopathy (retinal damage).

> **Mnemonic for Chloroquine Uses: MALARIA**
> * **M**alaria
> * **A**moebiasis (Extraintestinal / Amoebic liver abscess)
> * **L**upus erythematosus ([[Systemic lupus erythematosus]])
> * **A**rthritis [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]])
> * **R**eactions (Lepra reactions)
> * **I**nfectious mononucleosis
> * **A**moebic liver abscess (reinforcing its specific tissue amoebicidal role)

#### 2. Emetine and Dehydroemetine
* **Overview:** These are plant-derived alkaloids (from *Cephaelis ipecacuanha*). Dehydroemetine is a synthetic, slightly less toxic derivative.
* **Mechanism of Action:** Irreversibly blocks protein synthesis in the parasite by inhibiting ribosomal translocation.
* **Therapeutic Uses:** Historically used for severe amoebic dysentery and amoebic liver abscess.
* **Clinical Status:** Almost completely obsolete and replaced by nitroimidazoles due to their profound toxicity.
* **Adverse Effects:** High risk of severe cardiotoxicity (arrhythmias, [[Heart failure|congestive heart failure]], hypotension), severe myalgia, and neurotoxicity.

---

### Treatment Protocols for Tissue Amoebiasis

| Clinical Condition | Primary Drug Regimen | Alternative / Adjunct Therapy |
| :--- | :--- | :--- |
| **Severe Amoebic Dysentery (Intestinal Wall Invasion)** | Metronidazole (or Tinidazole) followed by a Luminal Amoebicide (e.g., Paromomycin or Diloxanide furoate) | Secnidazole or Ornidazole |
| **Amoebic Liver Abscess (Extraintestinal Invasion)** | Metronidazole (I.V. initially, then oral) + Luminal Amoebicide | Chloroquine (used if metronidazole fails or is contraindicated) |
| **Asymptomatic Cyst Passers** | Not indicated (Only [[Luminal Amoebicides]] are used) | N/A |

*Note: The obligatory use of a luminal amoebicide after tissue amoebicidal therapy is critical to eradicate surviving cysts in the gut lumen, thereby preventing recurrence and stopping fecal shedding of the parasite.*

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
