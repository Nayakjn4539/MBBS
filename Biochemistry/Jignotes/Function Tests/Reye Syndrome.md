---
status: pending
tags: []
subject: Biochemistry
topic: Function Tests
up: 601
---

# Reye Syndrome

Reye Syndrome is a rare but severe condition characterized by acute encephalopathy and fatty degeneration of the liver. From a biochemical and metabolic testing perspective, it presents with distinct disruptions in the [[Urea Cycle|urea cycle]] and pyrimidine synthesis. 

#### Biochemical Pathology and Secondary Orotic Aciduria
The core biochemical defect observed in Reye Syndrome involves severe dysfunction of the [[mitochondria]] within [[Bilirubin Metabolism|hepatocytes]].

*   **Mitochondrial Damage:** Severely damaged mitochondria lose their ability to properly utilize carbamoyl phosphate for the formation of urea within the urea cycle.
*   **Metabolic Shunting:** Because it cannot be utilized in the mitochondria, the accumulating carbamoyl phosphate is diverted and leaks into the cytosol.
*   **Secondary Orotic Aciduria:** In the cytosol, the excess carbamoyl phosphate drives the overproduction of orotic acid via the pyrimidine biosynthesis pathway. This results in a condition known as secondary orotic aciduria.

> [!warning] Diagram Alert
> Flowchart illustrating mitochondrial damage leading to carbamoyl phosphate buildup, its subsequent leakage into the cytosol, and the resulting secondary orotic aciduria

#### Differential Diagnosis: Primary vs. Secondary Orotic Aciduria
When evaluating orotic aciduria on a metabolic function test, it is critical to differentiate between primary genetic defects and secondary causes like Reye Syndrome.

| Feature | Primary Orotic Aciduria (Type I/II) | Secondary Orotic Aciduria (Reye Syndrome) |
| :--- | :--- | :--- |
| **Etiology** | Genetic deficiency of orotate phosphoribosyltransferase or OMP decarboxylase | Acquired severe mitochondrial damage |
| **Urea Cycle Function** | Normal | Severely impaired (Inability to use carbamoyl phosphate) |
| **Blood Ammonia Levels** | Normal | Elevated ([[Hyperammonemia]]) due to urea cycle failure |
| **Underlying Mechanism** | Blockage in the pyrimidine synthesis pathway | Excess cytosolic carbamoyl phosphate driving pyrimidine overproduction |

#### Differential Diagnosis: Reye-Like Syndrome 
Certain inherited metabolic disorders can present with clinical and biochemical features that closely mimic Reye Syndrome. 

*   **MCAD Deficiency:** Medium-chain acyl-CoA dehydrogenase deficiency (MCAD deficiency) is a genetic disorder of [[Hepatic Fatty Acid Oxidation|fatty acid oxidation]]. 
*   **Misdiagnosis:** Many pediatric cases presenting with acute encephalopathy and liver dysfunction that were previously and loosely diagnosed as Reye-like syndrome or [[sudden infant death syndrome]] were actually undiagnosed cases of MCAD deficiency.
*   **Diagnostic Markers:** A true MCAD deficiency can be distinguished from Reye Syndrome by examining urinary metabolic profiles. MCAD deficiency forces the metabolism of fatty acids through alternative pathways (like omega-oxidation), resulting in the excessive urinary excretion of medium-chain dicarboxylic acids, as well as medium-chain esters of [[glycine]] and carnitine.

#### Mnemonic for Reye Syndrome Biochemistry
To remember the metabolic consequence of Reye Syndrome: **REYE**
*   **R**ejected by mitochondria (carbamoyl phosphate cannot be used)
*   **E**xtra pyrimidines are formed in the cytosol
*   **Y**ields secondary orotic aciduria
*   **E**xclude MCAD deficiency (the classic Reye-like syndrome mimic)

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
