---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 300
---

# Oxidative Decarboxylation of Pyruvate

The oxidative decarboxylation of [[Pyruvate]] is a crucial, irreversible metabolic step that serves as the junction point linking [[Glycolysis]] to the [[Citric Acid Cycle|TCA cycle]]. Because it connects these two major pathways, it is frequently referred to as the **Link Reaction**.

*   **Substrate:** Pyruvate (3-carbon molecule)
*   **End Product:** Acetyl-CoA (2-carbon molecule) + CO2,
*   **Intracellular Site:** Mitochondrial matrix (Pyruvate must be transported from the cytosol into the mitochondria via a specific symporter).
*   **Enzyme:** [[Pyruvate Dehydrogenase Complex]] (PDH Complex).
*   **Nature of Reaction:** Completely irreversible. Hence, there is no net synthesis of glucose from lipids (fatty acids) in humans, as Acetyl-CoA cannot be converted back to Pyruvate.

> [!warning] Diagram Alert
> Flowchart showing the conversion of pyruvate to acetyl-CoA through the three enzymes of the PDH complex with the involvement of all 5 coenzymes

#### Components of the Pyruvate Dehydrogenase Complex (PDH)
The Pyruvate Dehydrogenase Complex is a massive multienzyme complex comprising multiple copies of three distinct enzymes and utilizing five different coenzymes.

**1. The Three Enzymes**
| Enzyme Designation | Enzyme Name | Function |
| :--- | :--- | :--- |
| **E1** | Pyruvate decarboxylase (or Pyruvate dehydrogenase) | Catalyzes the oxidative decarboxylation of Pyruvate. |
| **E2** | Dihydrolipoyl transacetylase | Transfers the acetyl group to Coenzyme A. |
| **E3** | Dihydrolipoyl dehydrogenase | Regenerates the oxidized form of Lipoic acid. |

**2. The Five Coenzymes**
The complex requires five specific coenzymes, most of which are derived from vitamins. 

*Mnemonic to remember the coenzymes:* **T**ender **L**oving **C**are **F**or **N**ancy

*   **T** - Thiamine pyrophosphate (TPP) (from Vitamin B1),,
*   **L** - Lipoic acid (Lipoamide),,
*   **C** - Coenzyme A (CoA) (from Pantothenic acid / Vitamin B5),,
*   **F** - FAD (from Riboflavin / Vitamin B2),,
*   **N** - NAD+ (from Niacin / Vitamin B3),,

#### Step-by-Step Reaction Mechanism
1.  **Decarboxylation:** Pyruvate loses its carboxyl group as CO2. The remaining 2-carbon (hydroxyethyl) molecule binds to Thiamine pyrophosphate on the E1 enzyme.
2.  **Oxidation and Transfer:** The hydroxyethyl group is oxidized to an acetyl group and transferred to Lipoic acid on the E2 enzyme, reducing the lipoamide disulfide bond.
3.  **Formation of Acetyl-CoA:** The acetyl group is transferred from lipoamide to Coenzyme A, releasing Acetyl-CoA.
4.  **Regeneration of Lipoamide:** The now-reduced dihydrolipoamide is oxidized back to its original disulfide form by FAD (on the E3 enzyme), reducing it to FADH2.
5.  **Regeneration of FAD:** FADH2 transfers its electrons to NAD+, producing [[NADH]] + H+ and restoring FAD. 

*Energetics:* The NADH generated enters the [[Electron Transport Chain]] to yield 2.5 ATP per molecule of Pyruvate (or 5 ATP per molecule of [[Glucose]]).

#### Regulation of Pyruvate Dehydrogenase Complex
The Pyruvate Dehydrogenase Complex is highly regulated to ensure Acetyl-CoA is produced only when needed for energy or fatty acid synthesis. Regulation occurs via two mechanisms:

**1. End-Product Inhibition (Allosteric Regulation)**
*   **Inhibitors:** High levels of Acetyl-CoA and NADH directly inhibit the complex.
*   **Activators:** High levels of Coenzyme A and NAD+.

**2. Covalent Modification (Phosphorylation/Dephosphorylation)**
The PDH complex oscillates between an active and inactive state mediated by two regulatory enzymes: PDH kinase and PDH phosphatase.

*   **Active State:** Dephosphorylated form.
*   **Inactive State:** Phosphorylated form.

| Regulatory Enzyme | Action on PDH | Modulators |
| :--- | :--- | :--- |
| **PDH kinase** | Phosphorylates (Inactivates PDH) | *Activated by:* High ATP/ADP, Acetyl-CoA, NADH <br> *Inhibited by:* Pyruvate,,, |
| **PDH phosphatase** | Dephosphorylates (Activates PDH) | *Activated by:* [[Calcium\|Calcium ions]] (Ca2+) (important in skeletal muscle during exercise), Insulin (in adipocytes) |

#### Clinical Significance & Applied Biochemistry

*   **Pyruvate Dehydrogenase Deficiency:** 
    *   A rare genetic disorder causing severe neurological disturbances and [[Metabolic Acidosis|Lactic acidosis]]. 
    *   *Pathogenesis:* Inability to convert pyruvate to acetyl-CoA forces the shunting of accumulated pyruvate into Lactic acid via lactate dehydrogenase.
    *   *Treatment:* Patients are managed with a ketogenic diet (high fat, low carbohydrate) to bypass the PDH step and provide alternative fuels to the brain.
*   **[[Vitamin B1|Thiamine Deficiency]] (Vitamin B1):** 
    *   Leads to disorders such as Beriberi and Wernicke-Korsakoff syndrome. 
    *   Because TPP is a critical coenzyme for PDH (and α-ketoglutarate dehydrogenase), its deficiency halts oxidative decarboxylation, leading to the toxic accumulation of Pyruvate and Lactic acid. This heavily impacts the central nervous system, which relies strictly on glucose oxidation.
*   **[[Arsenic Poisoning]]:** 
    *   Arsenite (trivalent arsenic) is highly toxic because it covalently binds to the sulfhydryl (-SH) groups of Lipoic acid.
    *   This directly inactivates the E2 component of the PDH complex (and α-ketoglutarate dehydrogenase), inhibiting cellular respiration and causing fatal Lactic acidosis.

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
