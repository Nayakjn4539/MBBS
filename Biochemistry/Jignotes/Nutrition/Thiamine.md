---
status: pending
tags: []
subject: Biochemistry
topic: Nutrition
up: 669
---
# Thiamine

### [[Vitamin B1|Thiamine]] (Vitamin B1)

Thiamine, also known as **Vitamin B1** or **Aneurine** (anti-beriberi factor), is a water-soluble vitamin essential for carbohydrate metabolism and neural function. It was the first B-complex vitamin to be isolated in a pure state.

#### Chemistry and Structure
* **Chemical Structure:** The thiamine molecule consists of a **pyrimidine ring** attached to a **thiazole ring** via a methylene bridge. 
* **Stability:** It is heat-stable in acidic solutions but is rapidly destroyed by heat in an alkaline medium.
* **Active Form:** The biologically active coenzyme form is **Thiamine Pyrophosphate (TPP)**, which is formed in the tissues (primarily the liver) by the enzyme *thiamine pyrophosphokinase*, utilizing [[Adenosine Triphosphate|ATP]] as the phosphate donor.

> [!warning] Diagram Alert
> Structure of Thiamine and its conversion to the active coenzyme Thiamine Pyrophosphate (TPP) using ATP

#### Dietary Sources and Requirements
* **Sources:** The richest sources include the aleurone layer of cereals (such as unpolished hand-pounded rice and whole wheat), yeast, germinal portions of seeds, legumes, nuts, liver, and meat. Milk is a poor source, but due to high consumption, it provides a significant amount.
* **Recommended Daily Allowance (RDA):** The requirement is directly related to carbohydrate intake (0.5 mg/1000 calories). 
  * **Adults:** 1.0 to 1.5 mg/day.
  * **Pregnancy and Lactation:** Requirements increase (additional 0.2 to 0.3 mg/day).

#### Coenzyme Functions of Thiamine Pyrophosphate (TPP)
Thiamine Pyrophosphate functions mainly in the **oxidative decarboxylation** of alpha-keto acids and in the transfer of ketol groups.

| Enzyme | Metabolic Pathway | Reaction Catalyzed |
| :--- | :--- | :--- |
| **Pyruvate Dehydrogenase (PDH)** | Link between [[Glycolysis]] and [[Citric Acid Cycle\|TCA cycle]] | [[Pyruvate]] $\rightarrow$ Acetyl-CoA + $CO_2$ |
| **\alpha-Ketoglutarate Dehydrogenase** | TCA Cycle | \alpha-Ketoglutarate $\rightarrow$ Succinyl-CoA + $CO_2$ |
| **Branched-chain \alpha-Keto Acid Dehydrogenase** | Metabolism of Branched-chain amino acids (Valine, Leucine, Isoleucine) | Oxidative decarboxylation of branched-chain keto acids |
| **Transketolase** | [[Hexose Monophosphate Shunt]] (HMP Pathway) | Transfers 2-carbon units (ketol groups) |

> **Mnemonic for TPP-dependent enzymes:** **ATP P**roducing **B**iochemical **T**ransformations
> * **A**lpha-ketoglutarate dehydrogenase
> * **T**ransketolase
> * **P**yruvate dehydrogenase
> * **B**ranched-chain \alpha-keto acid dehydrogenase

#### Deficiency Manifestations
Thiamine deficiency is primarily seen in populations consuming polished rice as a staple diet, and in chronic alcoholics. Due to the lack of TPP, pyruvate cannot be converted to Acetyl-CoA, leading to [[Metabolic Acidosis\|lactic acidosis]] and cellular energy depletion (especially in the brain and heart, which depend heavily on oxidative metabolism).

**1. Beriberi**
* **Dry Beriberi (Neurological form):** 
  * Characterized by peripheral neuritis, severe muscular weakness, fatigue, numbness, and a "pins and needles" sensation.
  * Patients present with an unsteady gait, muscle wasting, and loss of reflexes. Edema is typically absent.
* **Wet Beriberi (Cardiovascular form):** 
  * Characterized by generalized edema, palpitations, high-output cardiac failure, breathlessness, and dilated cardiomyopathy. 
  * **Shoshin beriberi** is an acute, fulminant form characterized by severe heart failure and metabolic abnormalities.
* **Infantile Beriberi:** 
  * Occurs in infants (typically 2-6 months old) born to thiamine-deficient mothers (breast milk is deficient in the vitamin). 
  * Manifests as sleeplessness, restlessness, vomiting, convulsions, tachycardia, and cardiac dilatation. It can rapidly progress to fatal cardiac failure.

**2. Wernicke-Korsakoff Syndrome (Cerebral Beriberi)**
Primarily seen in chronic alcoholics due to poor dietary intake and alcohol-induced malabsorption. 
* **Wernicke's Encephalopathy:** An acute life-threatening condition presenting with a classic triad:
  1. Ophthalmoplegia (weakness of eye muscles) and [[Nystagmus]]
  2. Ataxia (unsteady gait)
  3. Global confusion
* **Korsakoff's Psychosis (Dementia):** A chronic neurologic condition that develops as the encephalopathy progresses. It is characterized by severe memory loss, retrograde and anterograde amnesia, and **confabulation** (fabricating stories to fill memory gaps). 

#### Thiamine Antagonists (Antivitamins)
These compounds inhibit the absorption or biochemical action of thiamine:
* **Thiaminase:** An enzyme present in raw fish, ferns, and some seafood that cleaves the thiamine molecule, rendering it inactive. Consumption of raw fish can precipitate thiamine deficiency.
* **Pyrithiamine:** A synthetic structural analog where the thiazole ring is replaced by a pyridine ring. It is a potent competitive inhibitor.
* **Oxythiamine:** Another structural antagonist that replaces the amino group on the pyrimidine ring with a hydroxyl group.

#### Biochemical Assessment of Thiamine Status
* **Erythrocyte Transketolase Activity:** The most reliable and specific functional test. The activity of this enzyme in red blood cells is measured before and after the in vitro addition of TPP. A significant enhancement of activity confirms deficiency.
* **Urinary Excretion:** Measurement of urinary thiamine excretion (low in deficiency).
* **Blood Lactate and Pyruvate:** Elevated levels of [[Lactic Acid Formation|lactic acid]] and pyruvate in the blood, especially following a carbohydrate load, suggest diminished Pyruvate Dehydrogenase activity due to thiamine deficiency. 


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
