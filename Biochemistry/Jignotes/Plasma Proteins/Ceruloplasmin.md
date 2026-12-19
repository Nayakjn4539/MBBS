---
status: pending
tags: []
subject: Biochemistry
topic: Plasma Proteins
up: 613
---
# Ceruloplasmin

### General Characteristics
Ceruloplasmin (Cp) is a blue-colored glycoprotein and a major alpha-2 globulin present in the blood plasma. It is primarily recognized as the body's major copper-binding protein and plays an integral role in both copper metabolism and [[Iron Deficiency Anemia#Iron Metabolism|iron metabolism]].

### Synthesis and Structure
*   **Site of Synthesis:** It is predominantly synthesized by the hepatic parenchymal cells (liver), with a minor portion produced by [[lymphocytes]] and [[macrophages]].
*   **Molecular Weight:** Approximately 160,000 Daltons.
*   **Copper Content:** Each molecule contains 6 to 8 copper atoms. The copper is present in both Cu2+ (ferric) and Cu+ (ferrous) states, making up about 0.34% of the molecule's weight.
*   **Maturation:** The initial peptide formed is apo-ceruloplasmin. Copper is subsequently incorporated into this peptide by an intracellular ATPase, followed by the addition of carbohydrate side chains to form the functional holo-ceruloplasmin (holo-Cp). 
*   **Half-Life:** The normal plasma half-life of holo-Cp is 4 to 5 days.

> [!warning] Diagram Alert
> flowchart showing synthesis of apo-ceruloplasmin in hepatocytes, incorporation of copper via intracellular ATPase to form holo-ceruloplasmin, and subsequent release into the bloodstream

### Biological Functions
1.  **Copper Binding and Storage:** 
    *   Ceruloplasmin tightly binds 90% to 95% of the total [[copper]] content found in the plasma. 
    *   *Note:* Because copper is bound tightly to ceruloplasmin, it is not easily released to tissues. The remaining 5% to 10% of plasma copper is loosely bound to [[albumin]], which acts as the actual transport form of copper for tissue exchange.
2.  **Ferroxidase Activity:** 
    *   Ceruloplasmin is also known as serum ferroxidase. 
    *   It catalyzes the oxidation of [[Iron|ferrous iron]] (Fe2+) to ferric iron (Fe3+). 
    *   This conversion is essential because iron must be in the ferric state to be successfully incorporated into transferrin for transport throughout the body.
3.  **Antioxidant Action:** 
    *   It functions as an important antioxidant in the plasma, acting as a scavenger of free radicals.
4.  **Acute Phase Reactant:**
    *   It belongs to the class of positive [[acute phase proteins]]. Its concentration in the blood rises significantly during tissue injury, [[inflammation]], and neoplastic conditions.

**Mnemonic to remember functions:** **"C.A.F.E."**
*   **C**opper binding (90-95% of plasma copper)
*   **A**cute phase reactant
*   **F**erroxidase activity (Fe2+ to Fe3+)
*   **E**xtra antioxidant protection

### Reference/Normal Values
Normal serum/plasma levels of ceruloplasmin range between **25 to 50 mg/dL** (or 20–60 mg/dL depending on the laboratory standard). 
Specific reference ranges include:
*   **Adult Males:** 22 – 40 mg/dL
*   **Adult Females:** 25 – 60 mg/dL
*   **During Pregnancy:** 30 – 120 mg/dL

### Clinical Significance
Evaluating ceruloplasmin levels serves as a valuable diagnostic tool for various systemic and metabolic conditions.

#### Conditions Associated with Decreased Levels (Hypoceruloplasminemia)
| Disorder / Condition | Pathogenesis / Clinical Correlate |
| :--- | :--- |
| **[[Wilson's disease]]** | An autosomal recessive genetic disorder (mutation in the ATP7B gene) leading to defective excretion of copper into bile. Copper accumulates in the [[Bilirubin Metabolism\|hepatocytes]] and inhibits its incorporation into apo-ceruloplasmin, causing blood ceruloplasmin levels to drop drastically (**< 20 mg/dL**). |
| **[[Copper\|Menkes disease]]** | An X-linked disorder of copper absorption leading to systemic copper deficiency, presenting with low serum copper and low ceruloplasmin. |
| **[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]** | Ceruloplasmin, along with other proteins, is abnormally lost in the urine. |
| **[[Integrated Child Development Services\|Malnutrition]]** | General lack of protein and trace element precursors reduces its hepatic synthesis. |

#### Conditions Associated with Increased Levels (Hyperceruloplasminemia)
Because it is a positive acute phase protein, levels rise in response to stress, inflammation, and hormonal shifts:
*   **Hormonal States:** Pregnancy, use of [[oral contraceptives]], and general estrogen therapy.
*   **Inflammatory/Infectious States:** Acute and chronic infections (e.g., bacterial infections), [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], and various collagen disorders.
*   **Hepatic/Biliary Disease:** Active hepatitis, biliary cirrhosis, and obstructive biliary disease.
*   **Neoplastic Diseases:** Various [[Xeroderma Pigmentosum#Malignancies|malignancies]] and [[Molecualr Basis of Cancer|cancer]].
*   **Metabolic:** [[Hemochromatosis]].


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
