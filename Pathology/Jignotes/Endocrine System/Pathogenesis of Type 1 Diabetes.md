---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 883
---

# Pathogenesis of Type 1 Diabetes

### Pathogenesis of Type 1 Diabetes Mellitus

[[Type 1 Diabetes Mellitus]] (formerly known as juvenile-onset or insulin-dependent diabetes) accounts for 5-10% of all [[Diabetes Mellitus]] cases. It is primarily a disease of absolute deficiency in insulin secretion due to the destruction of pancreatic [[beta cells]]. 

Based on the underlying etiology, it is divided into two clinical subtypes:
*   **Type 1A (Immune-mediated):** Characterized by cell-mediated autoimmune destruction of beta cells.
*   **Type 1B (Idiopathic):** Lacks evidence of [[autoimmunity]] or known etiologies, but has a strong inherited component (frequently seen in individuals of Asian or African origin) and a marked tendency to develop [[Metabolic Acidosis|ketoacidosis]].

#### Pathogenesis of Type 1A (Immune-Mediated) Diabetes
The fundamental pathologic event in Type 1A DM is the immune-mediated destruction of beta cell mass. The pathogenesis is a complex interplay of three principal factors: genetic susceptibility, autoimmune factors, and environmental triggers.

**1. Genetic Susceptibility**
*   **Polygenic Inheritance:** The disease involves multiple genes conferring susceptibility. Identical twins show an approximately 50% concordance rate, indicating that genetics alone are insufficient and modifying environmental factors are necessary for disease development.
*   **HLA Linkage:** About half of the cases with a genetic predisposition have susceptibility genes located in the HLA region of chromosome 6 (MHC class II region). The disease is strongly associated with the HLA-DR3, HLA-DR4, and HLA-DQ locus haplotypes.

**2. Autoimmune Factors**
*   **Insulitis:** The histological hallmark of the disease is the presence of a prominent lymphocytic infiltrate in and around the pancreatic islets. This infiltrate predominantly consists of CD8+ T lymphocytes, along with variable numbers of CD4+ T lymphocytes and [[macrophages]].
*   **Selective Cell Destruction:** There is a highly specific destruction of beta cells via T-cell mediated cytotoxicity and [[apoptosis]], while other islet components (glucagon-producing alpha cells, somatostatin-producing delta cells, and PP cells) are notably spared.
*   **Autoantibodies:** The process is marked by circulating islet cell antibodies targeting specific autoantigens. These include autoantibodies to insulin, autoantibodies to glutamic acid decarboxylase (GAD65), and autoantibodies to tyrosine phosphatases (IA-2 and IA-2$\beta$).
*   **Associated Conditions:** The autoimmune nature is further evidenced by a 10-20% association with other [[autoimmune diseases]], such as [[Graves Disease|Graves disease]], [[Hashimoto thyroiditis]], Addison disease, and [[pernicious anemia]].

**3. Environmental Factors**
Environmental triggers act on genetically susceptible individuals, often initiating the disease process years before clinical presentation.
*   **Molecular Mimicry:** It is hypothesized that certain viral or dietary proteins share antigenic properties with human cell surface proteins. This cross-reactivity triggers a mistaken immune attack against native beta cells.
*   **Viral Infections:** Viral infections frequently precede the onset of autoimmune destruction. 
    *   *Mnemonic for Viral Triggers:* **C-M-M-M**
        *   **C**oxsackie B virus
        *   **M**umps
        *   **M**easles
        *   **M**ononucleosis (Infectious) / Cytomegalovirus
*   **Chemical Toxins:** Specific chemicals have been shown to experimentally induce Type 1A DM, including alloxan, streptozotocin, and pentamidine.
*   **Dietary and Nutritional Factors:** Early life exposure to bovine milk proteins is considered a potential trigger. Additionally, recent studies suggest a role for [[Osteomalacia and Rickets|vitamin D deficiency]] in disease pathogenesis.

> [!warning] Diagram Alert
> flowchart depicting the interplay of genetic susceptibility, viral triggers causing molecular mimicry, leading to insulitis, progressive beta cell destruction, and eventual clinical presentation of diabetes

#### Sequence of Clinical Evolution
1.  **Baseline:** Genetically susceptible individuals are born with a normal beta cell mass.
2.  **Trigger:** Exposure to an infectious or environmental factor initiates an autoimmune response against pancreatic beta cells acting as autoantigens.
3.  **Silent Progression:** The immune destruction of beta cells mediated by [[T lymphocytes]] continues silently over a period of months to years.
4.  **Clinical Onset:** Clinical manifestations of hyperglycemia and metabolic derangements do not appear until greater than 80% of the beta cell mass has been permanently destroyed.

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
