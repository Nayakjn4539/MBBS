---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Infancy And Childhood
up: 345
---

# Galactosemia

*Disclaimer: The provided sources only briefly mention galactosemia as an inborn error of metabolism causing cirrhosis and its importance in neonatal screening. To fulfill your request for comprehensive, exam-ready notes, the following detailed pathophysiology, morphological, and clinical information incorporates external medical knowledge. Please independently verify this external information.*

### Galactosemia

**Definition and Overview**
*   Galactosemia is a genetic, autosomal recessive [[Inborn errors of metabolism|inborn error of metabolism]] characterized by the inability to normally metabolize [[galactose]] into [[glucose]].
*   Normally, [[lactose]] (the main sugar in human and animal milk) is broken down in the gut into glucose and galactose. 
*   It is a critical component of neonatal screening programs because prompt early diagnosis and dietary intervention can prevent early death and severe [[Somatotropes|intellectual disability]].

**Etiology and Pathogenesis**
*   **Classic Galactosemia:** The most common and severe form, caused by a mutation in the gene encoding the enzyme Galactose-1-phosphate uridyltransferase (GALT).
*   **Rarer Variants:** Can also be caused by deficiencies in Galactokinase (GALK) or Uridine diphosphate galactose-4-epimerase (GALE).
*   *Mechanism of Injury:*
    1.  Ingestion of milk or lactose-containing products leads to the absorption of galactose.
    2.  Lack of the GALT enzyme leads to the toxic accumulation of galactose-1-phosphate in tissues.
    3.  Alternative metabolic pathways are forced to activate, converting excess galactose into galactitol (via the enzyme aldose reductase) and galactonate.
    4.  Galactitol is a highly osmotically active metabolite that draws water into cells, causing cellular swelling, dysfunction, and eventual apoptosis.
    5.  Accumulation primarily causes toxic damage to the liver, lens of the eye, kidneys, and cerebral cortex.

> [!warning] Diagram Alert
> Flowchart illustrating normal galactose metabolism vs. the metabolic block in classic Galactosemia, highlighting the buildup of Galactose-1-phosphate and Galactitol

**Morphology and Organ Involvement**
The morphologic changes in this disorder are primarily driven by toxic metabolite accumulation in specific parenchymal tissues.

| Organ System | Morphologic and Pathologic Changes |
| :--- | :--- |
| **Liver** | Early stages show extensive steatosis (fatty change). Progressive inflammatory injury and scarring eventually lead to macronodular or micronodular cirrhosis. Grossly marked by [[Chronic Liver Disease\|hepatomegaly]]. |
| **Eyes** | Accumulation of galactitol in the lens leads to osmotic swelling, opacity, and the formation of bilateral cataracts. |
| **[[Central Nervous System]]** | Characterized by neuronal loss, gliosis, and edema in the cerebral cortex and [[basal ganglia]]. Manifests clinically as severe intellectual disability. |
| **Kidneys** | Toxic damage to the proximal convoluted tubules results in aminoaciduria and proteinuria. |

**Clinical Features**
Infants typically appear normal at birth but rapidly develop symptoms within a few days of initiating milk feeding (breast milk or cow's milk formula).
*   **Gastrointestinal:** Vomiting, diarrhea, and severe [[failure to thrive]].
*   **Hepatic:** [[Jaundice]], hepatomegaly, bleeding diathesis (due to liver coagulation factor dysfunction), and eventual cirrhosis.
*   **Neurological:** Lethargy, hypotonia, and progressive intellectual disability if untreated.
*   **Ocular:** Bilateral cataracts (develop within a few weeks of life).
*   **Infectious Risk:** Markedly increased susceptibility to severe Escherichia coli sepsis (often a fatal complication if unrecognized).

> **Mnemonic for Clinical Features of Galactosemia: "GALACT"**
> *   **G** - Galactosuria / [[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia|Hypoglycemia]] (Glucose low)
> *   **A** - Aminoaciduria
> *   **L** - Liver enlargement (Hepatomegaly) / Cirrhosis
> *   **A** - [[Ascites]] / Abnormal bleeding
> *   **C** - Cataracts
> *   **T** - Tone decreased (Lethargy) / Tardy mind (Intellectual disability)

**Diagnosis**
*   **Neonatal Screening Programs:** Routinely performed worldwide on heel-prick blood spots to detect absent or reduced GALT enzyme activity (Beutler test).
*   **Urinalysis:** Presence of reducing substances in the urine (galactose) but a negative specific urine dipstick for glucose.
*   **Enzyme Assay:** Definitive diagnosis is made by quantitatively measuring GALT activity in circulating [[Red Cells|erythrocytes]].

**Treatment and Management**
*   **Dietary Restriction:** Immediate and lifelong elimination of galactose and lactose from the diet (e.g., using soy-based infant formulas instead of breast milk or cow's milk).
*   **Prognosis:** If the galactose-free diet is implemented immediately after birth, early death and severe intellectual disability can be prevented. However, some long-term complications (such as speech deficits, ataxia, and premature ovarian failure in females) may still occur despite strict dietary adherence.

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
