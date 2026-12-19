---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 849
---

# Magnesium Hydroxide as osmotic Purgatives

### [[Magnesium Hydroxide]] as an Osmotic Purgative

**Magnesium hydroxide** (chemically $Mg(OH)_2$), also widely known as **Milk of Magnesia**, is an inorganic salt that functions pharmacologically as a saline purgative or osmotic laxative. It acts efficiently on both the small intestine and large intestine to produce watery stool evacuation.

#### Mechanism of Action
The cathartic action of magnesium hydroxide relies on a dual mechanism involving osmotic water retention and hormone-induced motility:

1. **[[Osmosis]] and Fluid Retention:** 
   * As a poorly absorbed solute, it remains in the intestinal lumen and generates an osmotic gradient. 
   * In the stomach, it reacts to form osmotically active **magnesium chloride** ($MgCl_2$). 
   * This retains water in the intestines, leading to bowel distension.
   * The increased intraluminal volume stretches the bowel wall, mechanically stimulating [[peristalsis]] and producing defecation.
2. **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK) Release:** 
   * Magnesium salts actively stimulate the local release of cholecystokinin from the [[Parts of GI System|duodenum]].
   * CCK further increases intraluminal fluid and electrolyte accumulation, strongly augmenting intestinal motility.

*Note for exams:* For every additional milliequivalent (mEq) of $Mg^{2+}$ retained in the intestinal lumen, fecal weight increases by approximately 7 grams. 

> [!warning] Diagram Alert
> Flowchart showing the dual mechanism of Magnesium Hydroxide: Ingestion -> Osmotic fluid retention & CCK release -> Bowel distension -> Increased peristalsis -> Watery stool evacuation

#### Pharmacokinetics and Administration
* **Onset of Action:** Very rapid. Produces 300 to 600 mL of watery stool within **0.5 to 6 hours** (often strictly 1-3 hours).
* **Administration:** Best given orally, early morning on an empty stomach, accompanied by plenty of water. It is often administered with fruit juice to mask its characteristically bitter taste.
* **Dosage:** The standard purgative dose generally contains 40 to 120 mEq of $Mg^{2+}$.
* **Absorption:** It is largely nonabsorbable, but roughly **5% of the administered magnesium** is absorbed systemically into the bloodstream. This fraction is normally excreted unchanged by the kidneys.

#### Therapeutic Uses

| Clinical Indication | Details / Rationale |
| :--- | :--- |
| **[[Constipation]]** | Very effective for functional constipation, particularly **atonic constipation** (sluggish bowel) that is unresponsive to dietary fiber and fluids. |
| **Bowel Preparation** | Used to rapidly clear the bowel prior to gastrointestinal surgery, [[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy\|endoscopy]], or radiological examinations. |
| **[[Food Poisoning]] / Drug Toxicity** | Used to rapidly wash out poisonous materials and unabsorbed drugs from the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]]. |
| **Anthelmintic Adjunct** | Used occasionally to expel dead worm segments after administration of anthelmintic drugs (e.g., for *[[Taenia solium]]*). |
| **Acid-Peptic Disease** | In much lower doses, it acts as an **antacid** to neutralize gastric acid. Often combined with **aluminum hydroxide** to balance out the constipating effects of aluminum. |

#### Adverse Effects
* **[[Acute Diarrhoeal Diseases|Diarrhea]]:** Predictable, dose-related extension of its pharmacological effect.
* **Abdominal Cramps:** Sudden bowel distension can lead to severe cramping.
* **[[Vomiting]]:** Can occur if the administered solution is extremely hypertonic. 

#### Contraindications and Toxicity
The primary danger of magnesium hydroxide stems from its 5% systemic absorption. If the kidneys cannot excrete this load, dangerous systemic toxicity occurs. 

* **[[Acute renal failure|Renal Failure]]:** Strictly contraindicated in patients with impaired [[Renal Function Tests\|renal function]] due to the high risk of **[[hypermagnesemia]]**.
* **Small Children:** Avoided in infants and small children due to sensitivity to fluid shifts and magnesium toxicity. 

> **Mnemonic for Hypermagnesemia Toxicity:** **"MAG"** 
> * **M**uscle weakness (Causes **neuromuscular block**)
> * **A**rrhythmias / AV Block (Causes **cardiac depression** and **heart block**)
> * **G**roggy & Giddy (Causes **CNS depression**)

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
