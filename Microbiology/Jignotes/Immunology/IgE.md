---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 346
---
# Immunoglobulin E

### Structure and Properties of Immunoglobulin E (IgE)

IgE (IgE) is a specialized class of [[Antibody]] that plays a crucial role in mediating allergic reactions and defense against parasitic infections. It is synthesized by plasma cells located primarily in the linings of the respiratory and intestinal tracts. 

*   **Chemical Nature:** Monomeric glycoprotein molecule.
*   **Heavy Chain:** Possesses the epsilon heavy chain ($\epsilon$).
*   **Domains:** Contains one variable domain (VH) and four constant domains (CH1, CH2, CH3, and CH4). The presence of the extra CH4 domain makes it structurally similar to [[IgM]] (IgM) in terms of heavy chain length.
*   **Heat Lability:** Highly heat-labile; it is rapidly inactivated when heated at 56°C for 1 hour.
*   **Also Known As:** Historically referred to as reaginic antibodies or reagins.

**Table: Key Characteristics of IgE**

| Property | Description |
| :--- | :--- |
| **Molecular Weight** | 190,000 Daltons (8S molecule) |
| **Valency** | 2 (Monomer) |
| **Half-life** | 2-3 days |
| **Serum Concentration** | Lowest of all immunoglobulins (traces, a few nanograms/mL) |
| **Distribution** | Predominantly extravascular; mostly bound to effector cells |
| **Placental Transfer** | Negative |
| **Complement Fixation** | Negative |

---

### Functions and Clinical Significance

**1. Mediation of Type I Hypersensitivity Reactions**
IgE is the primary mediator of [[Type I Hypersensitivity Reaction]] (anaphylactic or atopic reactions).
*   **Homocytotropism:** IgE possesses a strong affinity for binding to the Fc receptors present on the surface of mast cells and [[basophils]].
*   **Sensitization and Degranulation:** Once an allergen enters the body, it cross-links two adjacent IgE molecules bound to the surface of a mast cell. This bridging triggers immediate cell degranulation.
*   **Release of Mediators:** Degranulation leads to the rapid release of primary mediators (e.g., [[histamine]], [[heparin]], [[serotonin]]) and secondary mediators (e.g., [[leukotrienes]], [[prostaglandins]]) that cause vascular permeability, smooth muscle contraction, and anaphylaxis.

> [!warning] Diagram Alert
> mechanism of type 1 hypersensitivity showing ige cross linking on the surface of a mast cell leading to degranulation and release of histamine

**2. Immunity Against Parasitic Infections**
IgE provides essential host defense against helminthic infections (e.g., intestinal worms).
*   It coats the surface of the parasites and attracts [[Neutrophil Structure and Function|eosinophils]].
*   Through antibody-dependent cellular cytotoxicity (ADCC), eosinophils bind to the Fc portion of the IgE and release toxic granules (like major basic protein) that destroy the parasite.

---

### Pathological Associations

Elevated levels of serum IgE are characteristically observed in:
*   **Atopic Disorders:** Conditions such as allergic asthma, hay fever (allergic rhinitis), and [[atopic dermatitis]] (eczema).
*   **Anaphylaxis:** Severe, life-threatening systemic allergic reactions.
*   **Parasitic Infestations:** Especially invasive nematodes, cestodes, and trematodes.
*   **Immunodeficiency Disorders:** Markedly elevated in [[Hyper-IgE syndrome]] (also known as Job's syndrome), a phagocytic immunodeficiency disorder characterized by recurrent staphylococcal abscesses and severe eczema.

---

### Laboratory Diagnosis

Since IgE is present in minute quantities in the serum, highly sensitive immunoassays are required for its detection:
*   **Radioimmunosorbent test (RIST):** Used to measure the *total* serum IgE concentration.
*   **Radioallergosorbent test (RAST):** Used to detect and quantify *allergen-specific* IgE antibodies in the patient's serum, helping identify the exact trigger for an allergic response.
*   **[[Enzyme-linked immunosorbent assay]] (ELISA):** Solid-phase assays commonly used in modern laboratories to quantify specific IgE levels safely without radioactivity.

---
**Mnemonic for IgE Functions and Properties:**
**"APE"**
*   **A**llergic reactions (Type I Hypersensitivity Reaction)
*   **P**arasitic defense (against helminths)
*   **E**xtravascular distribution (binds to mast cells)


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
