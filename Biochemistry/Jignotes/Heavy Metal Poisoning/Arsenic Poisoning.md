---
status: pending
tags: []
subject: Biochemistry
topic: Heavy Metal Poisoning
up: 704
---

# Arsenic Poisoning

[[Arsenic]] is a highly toxic heavy metal that poses a severe threat to human health by interfering with essential cellular metabolic pathways, particularly cellular respiration and [[adenosine triphosphate]] (ATP) generation. It is commonly encountered in occupational settings, agricultural chemicals, and contaminated water supplies. 

#### Sources of Exposure
*   **Contaminated Water:** Consumption of well water contaminated with arsenical pesticides or natural geologic deposits.
*   **Agricultural Chemicals:** Fruit sprays, [[pesticides]], insecticides, and rat poisons.
*   **Industrial Byproducts:** Emitted during metal smelting and manufacturing processes. 

#### Chemical Forms of Arsenic
Arsenic exists primarily in two forms, which dictate its mechanism of toxicity. Inorganic forms are far more toxic than organic arsenic compounds.
1.  **Trivalent arsenic** (Arsenite, $AsO_2^-$): The most toxic form.
2.  **Pentavalent arsenic** (Arsenate, $HAsO_4^{2-}$): Less toxic but still highly dangerous.

---

#### Biochemical Mechanisms of Toxicity

[[Arsenic toxicity]] occurs through two distinct biochemical mechanisms depending on the valence state of the ingested arsenic.

| Feature | Trivalent Arsenic (Arsenite) | Pentavalent Arsenic (Arsenate) |
| :--- | :--- | :--- |
| **Primary Target** | Sulfhydryl groups (-SH) of enzymes and coenzymes | Inorganic phosphate ($P_i$) binding sites on enzymes |
| **Specific Binding** | Forms a highly stable complex with lipoic acid | Competes with phosphate to form unstable arsenate esters |
| **Key Enzyme Inhibited** | [[Pyruvate dehydrogenase complex]] (PDHC) | Glyceraldehyde 3-phosphate dehydrogenase |
| **Metabolic Effect** | Halts the [[Citric Acid Cycle]] and [[Oxidative Phosphorylation\|oxidative phosphorylation]] | Uncouples oxidative phosphorylation and limits [[glycolysis]] |
| **End Result** | Accumulation of [[pyruvate]] and lactate, causing [[Metabolic Acidosis\|lactic acidosis]] | Dramatic reduction in net [[Adenosine Triphosphate\|ATP]] production |

**Enzymes Inhibited by Arsenite:**
Arsenite binds to the thiol groups of lipoic acid, making it unavailable as a coenzyme. This directly inactivates three major multi-enzyme complexes:
1.  **Pyruvate dehydrogenase** (PDH) 
2.  **[[Alpha-ketoglutarate dehydrogenase]]** 
3.  **Branched-chain alpha-keto acid dehydrogenase** 

> **Mnemonic:** 
> To remember the critical enzymes requiring lipoic acid that are inhibited by Arsenite, remember **PAB** (Arsenic **PAB**s the metabolism):
> **P** - Pyruvate dehydrogenase
> **A** - Alpha-ketoglutarate dehydrogenase
> **B** - Branched-chain alpha-keto acid dehydrogenase

> [!warning] Diagram Alert
> flowchart showing the biochemical mechanism of arsenic toxicity, specifically how arsenite binds to the thiol groups of lipoic acid in the pyruvate dehydrogenase complex and blocks the conversion of pyruvate to acetyl-CoA, leading to lactic acidosis

---

#### Clinical Manifestations

The clinical presentation of arsenic poisoning spans acute and chronic systemic features, heavily affecting the gastrointestinal, neurological, and hematological systems.

*   **Acute Symptoms:** Severe dizziness, cramps, vomiting, diarrhea, and anaphylactic-like reactions.
*   **Neurological:** Toxic encephalopathy, severe neurologic disturbances, peripheral paralysis, and death.
*   **Hematological:** [[Hemolytic Jaundice|Intravascular hemolysis]] resulting in hemoglobinemia and hemoglobinuria. It may also cause [[agranulocytosis]] and serves as a trigger for acquired porphyria.
*   **Hepatic:** Hepatitis and [[jaundice]] due to hepatocyte damage.
*   **Metabolic:** Lactic acidosis (due to pyruvate shunting to lactate) and generalized cellular anoxia. 

---

#### Diagnosis

*   **Tissue Analysis:** Chronic arsenic poisoning is best diagnosed by determining the arsenic concentration in tissues rich in [[Keratinocytes|keratin]] (which contains high amounts of sulfur/sulfhydryl groups).
    *   **Hair and Fingernails:** Normal individuals have about $0.5 \text{ mg/kg}$ of arsenic in their hair. In a chronically exposed individual, this concentration can be up to 100 times higher. 
    *   **Toxicity Footprint:** Traces of arsenic can be detected in hair and nails even long after the initial poisoning event.

---

#### Treatment and Detoxification

The primary treatment for heavy metal poisoning, including arsenic, is chelation therapy.

*   **Drug of Choice:** **[[Dimercaprol]]**, also known as **British antilewisite** (BAL) or 2,3-mercaptopropanol.
*   **Mechanism of Action:** 
    *   BAL contains multiple sulfhydryl (-SH) groups that possess a much higher affinity for the toxic arsenic ions than the body's own enzymes. 
    *   When administered, it actively pulls the metal ions away from the enzyme-lipoic acid complexes.
    *   It forms a stable, water-soluble chelate complex with arsenic, rendering it non-toxic. This complex is then readily excreted through the urine, restoring normal enzyme function.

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
