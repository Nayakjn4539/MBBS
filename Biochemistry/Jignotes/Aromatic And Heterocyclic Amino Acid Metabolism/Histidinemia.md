---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 527
---
# Histidinemia

Histidinemia is an inborn error of metabolism affecting the catabolic pathway of [[histidine]], a basic and semi-essential aromatic/heterocyclic amino acid.

#### 1. Biochemical Defect
*   **Deficient Enzyme:** Histidase (also known as histidine ammonia-lyase).
*   **Normal Pathway:** Under normal physiological conditions, histidine undergoes non-oxidative deamination catalyzed by histidase to form urocanic acid (urocanate) and [[ammonia]].
*   **Pathological Block:** The enzyme deficiency blocks the conversion of histidine into urocanic acid, causing histidine to accumulate in the blood, cerebrospinal fluid, and urine. 

> [!warning] Diagram Alert
> Flowchart of histidine degradation showing Histidine normally converting to Urocanic acid via Histidase (marked with a red cross to indicate the block), and an alternate transamination arrow shunting Histidine to Imidazole pyruvic acid

#### 2. Metabolic Consequences
Because the primary catabolic route is blocked, accumulated histidine is shunted into an alternative transamination pathway. This results in the overproduction and urinary excretion of several abnormal metabolites:
*   Imidazole pyruvic acid
*   Imidazole lactic acid
*   Imidazole acetic acid

#### 3. Genetics and Incidence
*   **Inheritance:** [[Autosomal recessive]] disease.
*   **Incidence:** Relatively common inborn error of metabolism, occurring in approximately 1 in 10,000 to 1 in 20,000 newborns.

#### 4. Clinical Features
Newborn screening programs have revealed that histidinemia is predominantly a **benign condition** in most individuals, allowing for normal mental development. However, when symptomatic, classical clinical manifestations include:
*   Mild mental retardation or intellectual disability.
*   Speech defects or significantly delayed speech development.

#### 5. Laboratory Diagnosis
| Diagnostic Modality | Findings in Histidinemia |
| :--- | :--- |
| **Urine analysis** | Elevated levels of histidine and imidazole pyruvic acid. |
| **Ferric chloride test** | Adding ferric chloride to the urine yields a green color due to the high concentration of imidazole pyruvic acid. *Clinical Pearl:* This positive test can easily be mistaken for [[Phenylketonuria\|phenylketonuria]] (PKU). |
| **Skin Biopsy / Sweat Test** | Normal skin contains histidase and produces urocanic acid as a natural constituent of sweat. In histidinemia, skin biopsies lack histidase activity, and sweat completely lacks urocanic acid. |
| **Blood tests** | Markedly elevated plasma histidine levels. |

#### 6. Treatment and Management
*   Because the condition is largely benign, rigorous medical intervention is rarely necessary.
*   If symptoms are present or intervention is desired, the biochemical abnormalities can be reversed by initiating a **low-histidine diet** (administering a protein hydrolysate free from histidine instead of intact protein). 

#### Easy-to-Remember Mnemonic
Remember the core features of Histidinemia with the mnemonic **HISS**:
*   **H** – Histidase deficiency
*   **I** – Imidazole pyruvic acid in urine (turns green with Ferric chloride)
*   **S** – Speech delay
*   **S** – [[Sweat]] lacks urocanic acid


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
