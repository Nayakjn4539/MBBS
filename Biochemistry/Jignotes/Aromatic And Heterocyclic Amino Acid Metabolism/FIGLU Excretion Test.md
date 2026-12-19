---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 528
---
# FIGLU Excretion Test

### FIGLU Excretion Test (Histidine Load Test)

The **FIGLU excretion test** (also known as the **Histidine load test**) is a highly sensitive diagnostic and functional assessment tool used primarily to detect **[[Anemia of Folate Deficiency|Folic acid deficiency]]** in patients. 

#### Biochemical Basis of FIGLU Formation
[[Histidine]] is a glucogenic, heterocyclic amino acid. During its normal catabolic degradation, it undergoes a series of reactions to eventually yield [[Glutamic acid|Glutamate]] and a one-carbon unit. 

1. **Deamination:** L-Histidine undergoes non-oxidative deamination to form **Urocanate** (urocanic acid). 
2. **Hydration & Ring Cleavage:** Urocanate is subsequently converted into 4-imidazole 5-propionate, and the imidazole ring is cleaved by a hydrolase to form **Formiminoglutamate** (commonly abbreviated as **FIGLU**). 
3. **Folate-Dependent Transfer:** The formimino group (-CH=NH) of FIGLU must be transferred to **Tetrahydrofolate** (THF), the active form of [[Folic Acid|Folic acid]]. 
4. **Final Product:** This transfer forms **N5-formimino THF** and liberates free **Glutamate**.

> [!warning] Diagram Alert
> Biochemical pathway showing the catabolic degradation of Histidine to FIGLU, and its subsequent folate-dependent conversion to Glutamate

#### Pathogenesis in Folate Deficiency
* In a state of **Folic acid deficiency**, there is an insufficient pool of cellular Tetrahydrofolate (THF). 
* Due to the lack of THF, the final step of Histidine catabolism is blocked (the transfer of the formimino group cannot occur).
* As a consequence, **FIGLU** accumulates in the tissues and blood, and is subsequently excreted in large amounts in the **urine**.

#### Procedure: The Histidine Load Test
Because standard dietary intake of Histidine might not produce enough FIGLU to be easily detectable in early or mild folate deficiency, an artificial "load" of the amino acid is provided to stress the metabolic pathway.

1. **Administration:** The patient is administered an oral loading dose of **Histidine** (typically about 5 grams given three times at 4-hourly intervals).
2. **Collection:** The patient's **urine** is collected for a 24-hour period starting from the initial dose.
3. **Measurement:** The total amount of urinary **FIGLU** excreted over the 24 hours is measured.

#### Interpretation of Results

| Test Outcome | Amount of Urinary FIGLU | Clinical Interpretation |
| :--- | :--- | :--- |
| **Normal** | Less than 30 mg/day | Normal Folic acid status. Sufficient Tetrahydrofolate is available to clear the histidine load. |
| **Abnormal (Positive)** | Significantly greater than 30 mg/day | **Folic acid deficiency** or a genetic **Formiminotransferase deficiency**. |

*Note: While a positive test is a classic indicator of folate deficiency, isolated genetic defects like Formiminotransferase deficiency will also result in elevated urinary FIGLU alongside neurological and physical defects, even if total body folate is normal.*

#### Mnemonic for FIGLU
To easily remember the clinical significance of this test:
**FIGLU**: **F**olate **I**nsufficiency **G**enerates **L**arge **U**rinary output (of FIGLU).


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
