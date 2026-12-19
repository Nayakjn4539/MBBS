---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 568
---

# Gilbert's Syndrome

Gilbert's Syndrome is a common, benign, inherited disorder of [[bilirubin metabolism]] characterized by mild, chronic unconjugated hyperbilirubinemia.

#### Genetics and Etiology
* **Inheritance:** It is primarily inherited as an autosomal dominant trait.
* **Genetic Mutation:** The syndrome is caused by mutations in the UGT1A1 gene, which encodes the bilirubin UDP-glucuronosyltransferase enzyme.

#### Pathophysiology and Biochemical Defects
Gilbert's Syndrome is not a single disease entity but rather a combination of metabolic defects:
* **Impaired Conjugation:** The activity of the hepatic enzyme UDP-glucuronyltransferase is reduced to approximately 30% of its normal capacity.
* **Defective Hepatic Uptake:** There is a specific defect in the uptake of unconjugated bilirubin by the liver cells.
* **Decreased Hepatic Clearance:** Overall clearance of [[bilirubin]] from the plasma is decreased.
* **Compensated Hemolysis:** The condition may sometimes be associated with a low-grade, compensated hemolysis.

> [!warning] Diagram Alert
> Flowchart showing the steps of bilirubin metabolism and identifying the partial block at hepatic uptake and UDP-glucuronyltransferase conjugation specific to Gilbert's Syndrome

#### Clinical Features
* **Age of Onset:** Typically detected suddenly during routine physical examinations between the ages of 18 to 25 years.
* **Gender:** It is more common in males than in females.
* **Symptoms:** Most patients are completely asymptomatic, presenting only with a mild [[Bilirubin Metabolism\|icterus]] of the [[sclera]]. When symptoms do occur, they are generally vague and can include fatigue, weakness, and [[Chronic abdominal pain|abdominal pain]].
* **Complications:** Unlike more severe forms of [[Hereditary Hyperbillirubinemia|hyperbilirubinemia]], it does NOT cause [[Pre-Hepatic Jaundice|kernicterus]] (toxic encephalopathy).

#### Laboratory Findings and Diagnosis
* **Serum Bilirubin:** Mildly elevated unconjugated bilirubin, typically around 3 mg/dL to 4 mg/dL (approximately 70 µmol/L), and rarely exceeds these levels under normal circumstances.
* **Routine Liver Tests:** Routine [[liver function tests]] (such as [[alanine transaminase]], [[aspartate transaminase]], and [[alkaline phosphatase]]) are strictly within the normal reference range.
* **Liver Histology:** Hepatic histology is generally normal, although there may be increased deposition of lipofuscin pigment.
* **Bile Characteristics:** The bile maintains its normal dark color, and bilirubin fractions consist mainly of diconjugates, though monoconjugates are slightly increased.

#### Treatment and Management
* **Reassurance:** Because it is a harmless and benign condition, patients usually require no specific medical therapy.
* **Phenobarbital Response:** Administration of the drug phenobarbital decreases the [[Bilirubin\|serum bilirubin]] levels to normal by successfully inducing the synthesis of UDP-glucuronosyltransferase.

#### Differential Diagnosis
It is important to clinically differentiate Gilbert's Syndrome from other congenital unconjugated hyperbilirubinemias, particularly [[Crigler-Najjar Syndrome]] Types I and II.

| Feature | Gilbert's Syndrome | Crigler-Najjar Syndrome (Type I) | Crigler-Najjar Syndrome (Type II) |
| :--- | :--- | :--- | :--- |
| **Total Serum Bilirubin** | Typically ~4 mg/dL (< 5 mg/dL) | 18–45 mg/dL (Usually > 20) | 6–25 mg/dL (Usually < 20) |
| **Enzyme Activity** | Reduced (~30% of normal) | Typically absent | Markedly reduced |
| **Response to Phenobarbital**| Decreases bilirubin to normal | None | Decreases bilirubin by >25% |
| **Kernicterus Risk** | No | Usual/High | Rare |
| **Bile Color** | Normal dark color | Pale or colorless | Pigmented |

#### Mnemonic
To easily remember the key features, use the mnemonic **GILBERT**:
* **G** - **G**enetics: Autosomal dominant trait, UGT1A1 gene mutation.
* **I** - **I**ndirect/Unconjugated hyperbilirubinemia.
* **L** - **L**iver function tests are normal.
* **B** - **B**enign condition.
* **E** - **E**nzyme UDP-glucuronyltransferase is reduced but still functioning.
* **R** - **R**esponds well to Phenobarbital.
* **T** - **T**eens and Twenties (the usual age of detection).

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
