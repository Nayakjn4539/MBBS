---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 335
---

# Antigen-Host Relationship

### Classification Based on Antigen-Host Relationship

The relationship between the antigen and the host is a primary determinant of immunogenicity. The fundamental rule of immunology is the concept of **foreignness**; the **immune system** typically only mounts an **immune response** against non-self entities. Based on this relationship, antigens are classified into the following categories:

#### 1. Autoantigens (Self-Antigens)
*   **Definition**: These are antigens that belong to the host's own cells and tissues.
*   **Immunogenicity**: Under normal physiological conditions, they are strictly non-immunogenic.
*   **Mechanism of Tolerance**: The host recognizes these antigens as "self" and does not react to them due to a protective mechanism called **[[immunological tolerance]]**. This tolerance is developed through continuous contact with these self-antigens during the developmental stages of the **immune system**.
*   **Pathological Alterations**: 
    *   **Autoimmune Disease**: If there is a breakdown in the mechanisms maintaining **immunological tolerance**, the body begins generating an **immune response** against its own tissues, leading to autoimmune disorders.
    *   **Biological Alteration**: Sometimes, self-antigens can be biologically or structurally modified (e.g., due to infection, irradiation, or malignant transformation in **[[Molecualr Basis of Cancer|cancer cells]]**). These modified antigens are perceived as non-self and become immunogenic.

#### 2. Alloantigens (Isoantigens)
*   **Definition**: These are antigens that are present in some individuals of a given species but are absent in other individuals of the same species.
*   **Immunogenicity**: They are highly immunogenic when introduced into an individual of the same species who genetically lacks that specific antigen.
*   **Clinical Significance**:
    *   **[[Blood Group Antigens]]**: Antigens found on the surface of **[[Red Cells\|erythrocytes]]** (e.g., ABO and Rh blood group systems). These dictate compatibility for **[[Cross Matching and Principles of Blood Transfusion|blood transfusion]]** and are responsible for conditions like **[[hemolytic disease of the newborn]]**.
    *   **[[Major Histocompatibility Complex]] (MHC)**: Also known as **Human Leukocyte Antigens (HLA)** in humans, these are cell membrane glycoproteins that play a critical role in recognizing self vs. non-self and are the primary targets responsible for **[[immunosuppression and rejection following Heart transplantation#Allograft Rejection|allograft rejection]]** in **tissue transplantation**.

#### 3. Heteroantigens (Foreign Antigens)
*   **Definition**: Antigens that belong to a completely different, phylogenetically unrelated species.
*   **Immunogenicity**: Because they are entirely foreign, they are highly immunogenic. The greater the phylogenetic distance between the antigen source and the host, the stronger the **immune response**.
*   **Examples**: **Microbial antigens** (e.g., **[[bacterial exotoxins]]**, viral capsids, fungal spores), animal proteins (e.g., therapeutic horse serum), and plant pollens.

#### 4. Heterophile Antigens
*   **Definition**: These are identical or closely related antigens that are widely distributed across different, unrelated species (e.g., humans, animals, plants, and bacteria).
*   **Mechanism**: Because the structural epitopes are shared, **heterophile antibodies** produced against an antigen from one species can cross-react with antigens from a completely different species.
*   **Clinical Significance (Diagnostic Serology)**:
    *   **Weil-Felix reaction**: A serological test used for the diagnosis of **[[rickettsial infections]]** (e.g., **[[typhus]]**). It exploits the cross-reactivity between carbohydrate antigens of **Rickettsia** species and certain non-motile strains of **Proteus** species (*Proteus vulgaris* OX-2, OX-19, and *Proteus mirabilis* OX-K).
    *   **Paul-Bunnell test**: Used to diagnose **[[infectious mononucleosis]]** caused by the **[[Epstein-Barr virus]]**. The patient's serum develops **heterophile antibodies** that incidentally cross-react with and agglutinate **sheep erythrocytes**.

#### 5. Organ-Specific Antigens
*   **Definition**: Antigens that are strictly confined to a particular organ but may share identical specificity across different animal species.
*   **Examples**: **Brain tissue**, **kidney tissue**, and **lens protein** of the eye.
*   **Clinical Significance**: Because brain-specific antigens are shared between humans and sheep, historical **anti-rabies vaccines** prepared from sheep brain tissue sometimes induced an **immune response** against the human recipient's own nervous tissue, causing severe neuroparalytic complications.

> [!warning] Diagram Alert
> flowchart showing the classification of antigens based on their relationship with the host (Autoantigens, Alloantigens, Heteroantigens, Heterophile antigens) with one key clinical or diagnostic example for each category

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
