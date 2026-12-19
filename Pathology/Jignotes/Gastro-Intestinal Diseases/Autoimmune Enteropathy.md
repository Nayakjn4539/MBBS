---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 592
---

# Autoimmune Enteropathy

The provided sources and our conversation history do not contain any relevant information regarding Autoimmune Enteropathy. Therefore, the following comprehensive response is drawn entirely from outside medical knowledge, and you may want to independently verify this information.

**Overview of Autoimmune Enteropathy**
Autoimmune enteropathy (AIE) is a rare, severe condition characterized by intractable diarrhea, malabsorption, and specific histological changes in the small intestine, driven by an autoimmune attack against the intestinal mucosa.

**Pathogenesis and Genetics**
*   **IPEX Syndrome:** The most well-known form of AIE occurs as part of the IPEX syndrome (Immune dysregulation, Polyendocrinopathy, Enteropathy, X-linked).
*   **FOXP3 Mutation:** IPEX is caused by germline mutations in the *FOXP3* gene, which is located on the X chromosome. The FOXP3 protein is a master transcription factor essential for the development and function of CD4+ regulatory T cells (Tregs).
*   **Treg Dysfunction:** A lack of functional Tregs leads to a loss of self-tolerance, allowing autoreactive T cells to attack the host's own tissues, predominantly the enterocytes of the gut.
*   **Autoantibodies:** Patients typically develop circulating autoantibodies against enterocytes (anti-enterocyte antibodies) and goblet cells, although the primary tissue damage is largely T-cell mediated.

**Clinical Features**
*   **Severe Diarrhea:** Typically presents in the first few months of life with severe, watery, secretory diarrhea.
*   **Malabsorption & Failure to Thrive:** The intractable diarrhea leads to severe malabsorption, electrolyte imbalances, and failure to thrive, frequently requiring total parenteral nutrition (TPN) to maintain caloric intake.
*   **Associated Autoimmune Conditions:** As part of a systemic immune dysregulation (like IPEX), patients often present with type 1 diabetes mellitus (often neonatal), autoimmune thyroiditis, eczema, or autoimmune cytopenias (e.g., hemolytic anemia, thrombocytopenia).
*   **Adult-onset AIE:** Though extremely rare, non-IPEX variants of autoimmune enteropathy can occur in adults. These cases often have a different genetic basis or occur secondary to other autoimmune conditions or immunodeficiency states (e.g., common variable immunodeficiency).

**Morphology and Histopathology**
A biopsy of the small intestine (and sometimes stomach or colon) is essential for diagnosis.
*   **Villous Atrophy:** Marked blunting or complete atrophy of the intestinal villi is observed, presenting similarly to what is seen in severe celiac disease.
*   **Crypt Apoptosis:** A prominent and defining feature is increased apoptosis of epithelial cells within the crypts (crypt abscesses may also be present).
*   **Inflammatory Infiltrate:** The lamina propria is expanded by a dense mononuclear inflammatory infiltrate composed of lymphocytes and plasma cells.
*   **Absence of Goblet Cells and Paneth Cells:** There is often a marked depletion or complete absence of goblet cells and Paneth cells, helping to distinguish it from celiac disease.
*   **No Response to Dietary Restriction:** Unlike celiac disease, the histological damage does not improve with a gluten-free diet.

**Diagnosis**
*   **Clinical Suspicion:** Unrelenting diarrhea in a neonate or infant, particularly a male presenting with other autoimmune endocrinopathies.
*   **Serology:** Detection of anti-enterocyte or anti-goblet cell antibodies.
*   **Genetics:** Genetic testing for *FOXP3* gene mutations confirms the diagnosis of IPEX syndrome.
*   **Histopathology:** Endoscopic biopsy demonstrating the triad of villous atrophy, crypt apoptosis, and goblet cell depletion.

**Treatment**
*   **Immunosuppression:** High-dose systemic corticosteroids are typically the first line of defense. Maintenance therapy often requires calcineurin inhibitors (e.g., tacrolimus, cyclosporine) or mTOR inhibitors (e.g., sirolimus).
*   **Supportive Care:** Nutritional support via TPN is often necessary to manage the severe malabsorption and ensure adequate growth in infants.
*   **Hematopoietic Stem Cell Transplantation (HSCT):** For patients with IPEX syndrome, allogeneic bone marrow or stem cell transplantation is the only definitive, curative therapy, as it replaces the defective regulatory T cells with functional ones from a donor.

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
