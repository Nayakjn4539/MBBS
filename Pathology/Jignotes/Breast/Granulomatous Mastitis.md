---
status: pending
tags: []
subject: Pathology
topic: Breast
up: 842
---

# Granulomatous Mastitis

The provided sources do not contain specific information regarding Granulomatous Mastitis, noting only that inflammations (mastitis) are broadly categorized among the non-neoplastic conditions of the breast. 

To fully answer your query, I have provided a comprehensive medical overview of Granulomatous Mastitis below. **Please note that this detailed information is from outside of the given sources, and you may want to independently verify it.**

### Granulomatous Mastitis

**Definition and Overview**
Granulomatous mastitis (GM) is a rare, benign, and chronic inflammatory condition of the breast. It is characterized histologically by the formation of granulomas—collections of activated macrophages (epithelioid histiocytes) and multinucleated giant cells—centered around the breast lobules. 

**Clinical Presentation**
Because of its clinical presentation, granulomatous mastitis is often mistaken for breast carcinoma or a breast abscess.
*   **Breast Mass:** Patients typically present with a firm, unilateral, tender or painful palpable mass.
*   **Skin Changes:** The overlying skin may show inflammation, erythema, induration, and ulceration. Sinus tracts draining purulent material to the skin surface are common in advanced cases.
*   **Nipple and Nodes:** Nipple retraction and reactive axillary lymphadenopathy can occur, further mimicking the clinical signs of breast cancer.
*   **Demographics:** It most frequently affects women of childbearing age, often within a few years following pregnancy and lactation.

**Etiology and Classification**
Granulomatous mastitis is generally classified based on its underlying cause:
1.  **Idiopathic Granulomatous Mastitis (IGM):** The most common presentation. It is a diagnosis of exclusion. The exact cause is unknown, but it is widely believed to be a localized autoimmune response to extravasated protein-rich luminal secretions from the breast ducts, possibly triggered by prior lactation, trauma, or oral contraceptive use.
2.  **Infectious Causes:** 
    *   *Corynebacterium kroppenstedtii:* Specifically associated with a histologic variant known as cystic neutrophilic granulomatous mastitis.
    *   *Mycobacterium tuberculosis:* Tuberculous mastitis must always be ruled out, especially in endemic areas.
    *   *Fungal or Parasitic Infections:* Rare, but possible causes of granulomatous inflammation.
3.  **Systemic Granulomatous Diseases:** The breast can be secondarily involved by systemic conditions such as Sarcoidosis, Granulomatosis with polyangiitis (Wegener's), or Crohn disease.

**Histopathology (Microscopic Features)**
*   **Centrilobular Granulomas:** The hallmark feature is the presence of non-caseating granulomas centered on the terminal duct lobular units.
*   **Cellular Composition:** The granulomas are composed of epithelioid histiocytes and multinucleated giant cells (both Langhans and foreign-body types).
*   **Mixed Inflammatory Infiltrate:** A surrounding infiltrate of lymphocytes, plasma cells, and neutrophils is typically present.
*   **Microabscesses:** Neutrophilic microabscesses are frequently observed within or adjacent to the granulomas.
*   **Absence of Caseation:** Unlike tuberculosis, idiopathic GM generally lacks caseous (cheesy) necrosis. If caseous necrosis is found, an infectious etiology like TB must be heavily suspected.

**Diagnosis**
*   **Tissue Biopsy:** A core needle biopsy is absolutely essential to definitively rule out inflammatory breast cancer and establish the presence of granulomatous inflammation.
*   **Microbiology and Special Stains:** To diagnose the *idiopathic* form, all infectious causes must be excluded. The biopsy tissue should be subjected to Gram stains, acid-fast bacilli (AFB) stains (like Ziehl-Neelsen for mycobacteria), and fungal stains (like PAS or Grocott's methenamine silver), alongside bacterial and fungal tissue cultures.

**Management**
*   **Infectious GM:** Treated with targeted antibiotic, antifungal, or antitubercular therapy.
*   **Idiopathic GM:** Management can be challenging and involves a step-wise approach:
    *   *Observation:* Mild cases may spontaneously resolve over several months.
    *   *Corticosteroids:* The first-line medical therapy to reduce the autoimmune/inflammatory response.
    *   *Immunosuppressants:* Agents like Methotrexate may be used for steroid-refractory cases or to limit steroid toxicity.
    *   *Surgery:* Wide local excision is generally reserved for refractory, complicated cases with severe sinus tracts, as surgery in inflamed tissue carries a high risk of poor wound healing, fistula formation, and disease recurrence.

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
