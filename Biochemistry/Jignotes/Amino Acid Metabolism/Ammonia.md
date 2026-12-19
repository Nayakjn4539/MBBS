---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acid Metabolism
up: 480
---

# Ammonia

### Formation of Ammonia

The first step in the catabolism of [[amino acids]] is the removal of the amino group to form ammonia. Because free ammonia is highly toxic, its production and disposal are carefully regulated within the body.

**Pathways Producing Ammonia:**
*   **Transdeamination:** The major pathway for ammonia generation from amino acids, which involves the sequential action of [[transamination]] and oxidative deamination.
*   **Deamination of Biogenic Amines:** Amines such as [[Dopamine Precursor - Levodopa|dopamine]] and [[epinephrine]] are deaminated by [[Monoamine Oxidase Inhibitors\|monoamine oxidase]] to release ammonia.
*   **Catabolism of Purines and Pyrimidines:** Breakdown of nucleotide bases releases ammonia.
*   **Intestinal Bacterial Action:** Bacterial urease acts on urea in the intestinal lumen to generate ammonia, which is then absorbed into the portal circulation.
*   **Action of Glutaminase:** Hydrolysis of [[glutamine]] by glutaminase in the kidneys and intestine yields ammonia and glutamate.

---

### Transamination

Transamination is the exchange of an alpha-amino group from an [[amino acid]] to an alpha-keto acid, forming a new amino acid and a new alpha-keto acid. 

*   **Enzymes involved:** Catalyzed by aminotransferases (also known as transaminases).
*   **Coenzyme:** Requires pyridoxal phosphate (PLP), a derivative of [[vitamin B6]].
*   **Physiological Role:** It acts to funnel the amino groups from almost all amino acids onto alpha-ketoglutarate, concentrating them in the form of glutamate.

**Exceptions to Transamination:**
Not all amino acids undergo transamination. 
> **Mnemonic:** **P**lease **L**eave **H**ot **T**ea 
> *   **P**roline
> *   **L**ysine
> *   **H**ydroxyproline
> *   **T**hreonine

---

### Transdeamination (Oxidative Deamination)

Since glutamate is the collection center for amino groups, it is the only amino acid that undergoes rapid oxidative deamination at a significant rate.

*   **Definition:** The physiologically coupled processes of transamination and oxidative deamination are collectively called transdeamination.
*   **Enzyme:** Glutamate dehydrogenase (GDH) acts on glutamate in the liver mitochondria.
*   **Mechanism:** Glutamate is oxidatively deaminated to yield alpha-ketoglutarate and free ammonia. This enzyme is unique because it can utilize either NAD+ or NADP+ as a coenzyme.

> [!warning] Diagram Alert
> mechanism of transdeamination showing amino acids funneling into glutamate via transaminases, followed by glutamate dehydrogenase releasing free ammonia

---

### Transportation of Ammonia

Free ammonia is extremely toxic to the [[central nervous system]] and must be transported from peripheral tissues to the liver in non-toxic forms.

1.  **Transport from the Brain and Most Extrahepatic Tissues (Glutamine):**
    *   Intracellular ammonia is rapidly trapped by combining with glutamate to form glutamine.
    *   This ATP-dependent reaction is catalyzed by glutamine synthetase.
    *   Glutamine freely diffuses into the blood and acts as the major transport form and storehouse of ammonia.
2.  **Transport from Skeletal Muscle ([[Alanine]]):**
    *   In exercising muscle, ammonia is transferred to [[pyruvate]] (derived from [[glycolysis]]) to form alanine.
    *   Alanine travels through the blood to the liver, where it undergoes transamination back to pyruvate, releasing the amino group for detoxification via the [[glucose-alanine cycle]] (or Cahill cycle).

---

### Detoxification of Ammonia

1.  **First Line of Defense (Trapping):** Immediate trapping of ammonia by glutamate to form glutamine inside the cells (especially astrocytes in the brain) serves to rapidly detoxify it locally.
2.  **Final Disposal ([[Urea Cycle]]):** The ultimate disposal route for ammonia is its conversion into urea in the liver. Urea is non-toxic and is safely carried through the blood to the kidneys for excretion in urine.

---

### Clinical Importance of Ammonia & Toxicity

Normal plasma ammonia levels are kept extremely low (10-20 mcg/dL or 5-35 µmol/L). Elevated levels result in [[hyperammonemia]], which is a life-threatening medical emergency.

**Mechanisms of Ammonia Toxicity in the Brain:**
*   **ATP Depletion:** High ammonia drives the glutamate dehydrogenase reaction towards glutamate synthesis, heavily depleting alpha-ketoglutarate from the [[Citric Acid Cycle\|TCA cycle]]. This halts cellular respiration and causes severe [[Adenosine Triphosphate|ATP]] depletion in neurons.
*   **Neurotransmitter Imbalance:** The continuous consumption of glutamate for glutamine synthesis depletes the brain's pool of glutamate, thereby reducing the synthesis of [[Gamma-Aminobutyric Acid|GABA]] (an inhibitory neurotransmitter).
*   **Cerebral Edema:** The massive accumulation of glutamine in astrocytes acts as an osmolyte, drawing water into the cells and causing astrocyte swelling and [[cerebral edema]].

**Clinical Features of Ammonia Intoxication:**
*   Symptoms include tremor, slurred speech, blurred vision, ataxia, lethargy, vomiting, and convulsions.
*   It rapidly progresses to hepatic encephalopathy, deep coma, and death.

**Major Causes of Hyperammonemia:**
| **Type** | **Etiology/Mechanism** |
| :--- | :--- |
| **Acquired Hyperammonemia** | Due to [[Chronic Liver Disease\|liver disease]] (e.g., [[Acute viral Hepatitis\|viral hepatitis]], alcoholic cirrhosis). Portal-systemic shunting allows ammonia-rich portal blood to bypass the liver, directly entering the systemic circulation. |
| **Congenital Hyperammonemia** | Inherited enzymatic defects in the urea cycle (e.g., ornithine transcarbamoylase deficiency) severely impair ammonia detoxification. |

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
