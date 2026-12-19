---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 591
---

# Celiac Disease

### Definition and Overview
Celiac Disease (also known as Celiac Sprue or Gluten sensitive enteropathy) is an immune-mediated chronic intestinal disorder resulting from hypersensitivity to gluten in genetically susceptible individuals. It primarily affects the Duodenum and leads to mucosal inflammation, architectural distortion, and subsequent [[Malabsorption syndrome]].

### Aetiology and Genetic Predisposition
*   **Genetic Factors:** Strongly associated with specific HLA class II alleles, predominantly **HLA-DQ2** and **HLA-DQ8**.
*   **Environmental Trigger:** Exposure to gluten, specifically its alcohol-soluble pathogenic fraction called **Gliadin**.
*   **Associated Immune Deficiencies:** Patients have an increased incidence of concurrent **[[IgA deficiency]]**.

**Mnemonic for Gluten-Containing Foods to Avoid:** 
Remember the word **BROW**:
*   **B**arley
*   **R**ye
*   **O**ats 
*   **W**heat

### Pathogenesis
The mechanism of tissue injury is primarily an immune-mediated cascade:
1.  Ingested gluten is broken down into Gliadin peptides, which resist degradation by gastric and pancreatic enzymes.
2.  Gliadin crosses the intestinal epithelium and is deamidated by the subepithelial enzyme **Tissue transglutaminase** (tTG).
3.  Deamidated Gliadin peptides are actively presented by antigen-presenting cells via **HLA-DQ2** or **HLA-DQ8** molecules.
4.  This interaction stimulates CD4+ Helper T-cells, which release pro-inflammatory cytokines, causing local tissue damage.
5.  The immune response also triggers B-cells to produce specific autoantibodies (against tTG, endomysium, and gliadin).

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of celiac disease from gluten ingestion to t-cell mediated immune response and eventual villous atrophy

### Clinical Features
The clinical presentation varies significantly based on age and the severity of the mucosal involvement:
*   **Children:** Classically present with abdominal distension, chronic diarrhea, and failure to thrive.
*   **Adults:** Often present with chronic diarrhea, bloating, flatulence, weight loss, and signs of nutrient deficiencies (e.g., microcytic hypochromic anemia from iron deficiency or megaloblastic anemia from folate/B12 deficiency).
*   **Extra-intestinal Manifestations:** Strongly associated with **[[Dermatitis herpetiformis]]**, an intensely pruritic vesicular skin rash. It is characterized by IgA immune complex deposition at the tips of dermal papillae. Both the enteropathy and the rash resolve with a gluten-free diet.

### Laboratory Diagnosis (Serology)
Serologic evaluation is critical for screening and diagnosis. Because Celiac Disease is associated with IgA deficiency, IgG levels of these antibodies are evaluated if the patient's total IgA is deficient.

| Antibody Marker | Diagnostic Significance |
| :--- | :--- |
| **Antiendomysial antibodies** (IgA) | Highly specific indicator for the disease. |
| **Antitransglutaminase antibodies** (Anti-tTG IgA) | Excellent screening test; highly sensitive and specific. |
| **Antigliadin antibodies** (IgA and IgG) | Less specific but historically used; useful in young children. |

### Histopathology (Morphology)
Pathological changes are most pronounced in the **Duodenum**, while the jejunum and ileum are typically less involved. Diagnosis relies heavily on endoscopic biopsy of the duodenal mucosa. 

**Microscopic Features:**
*   **Villous atrophy:** Diffuse enteritis with flattening, blunting, or total loss of intestinal villi, leading to a marked reduction in the absorptive surface area.
*   **Crypt hyperplasia:** In an attempt to maintain mucosal thickness, the crypts become elongated, hyperplastic, and tortuous with an increased number of mitotic figures.
*   **Intraepithelial lymphocytes (IELs):** A striking increase in CD8+ T lymphocytes infiltrating the surface epithelium.
*   **Lamina Propria Infiltrate:** Dense infiltration by plasma cells, lymphocytes, macrophages, and mast cells.
*   **Epithelial Changes:** Vacuolar degeneration of the surface epithelium and loss of microvilli.

The severity of these histological changes is formally graded using the **Marsh score**, which quantitates the extent of the disease based on the ratio of IELs, the degree of crypt hyperplasia, and the severity of villous atrophy.

> [!warning] Diagram Alert
> microscopic features of celiac disease highlighting the triad of villous atrophy, crypt hyperplasia, and increased intraepithelial lymphocytes

### Treatment and Reversibility
*   The cornerstone of management is strict, lifelong adherence to a **gluten-free diet**.
*   With the exclusion of gluten, the mucosal histology typically reverts to normal, and clinical symptoms resolve.

### Complications
If a patient develops refractory disease or symptoms recur despite strict adherence to a gluten-free diet, complications must be suspected. Long-standing, untreated disease increases the risk of:
1.  **Enteropathy-associated T-cell lymphoma** (EATL)
2.  Small bowel adenocarcinoma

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
