---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 172
---

# Hematopoetic Stem cell Transplantation

# Hematopoietic Stem Cell Transplantation

Hematopoietic stem cell transplantation (HSCT) is a highly specialized medical procedure used to treat various hematologic malignancies, bone marrow failure syndromes, and inherited immunodeficiency states. It involves the infusion of multipotent hematopoietic stem cells (HSCs) to reconstitute the patient's immune and hematopoietic systems.

### Types of Hematopoietic Stem Cell Transplants
Depending on the genetic relationship between the donor and the recipient, HSCT is classified into three main categories:
*   **Autologous transplantation**: The patient's own hematopoietic stem cells are removed, cryopreserved, and re-infused after therapeutic conditioning. 
*   **Allogeneic transplantation**: Hematopoietic stem cells are obtained from a different individual (donor) whose Human Leukocyte Antigen (HLA) profile matches the recipient's as closely as possible.
*   **Syngeneic transplantation**: A rare form of allogeneic transplant where the hematopoietic stem cells are obtained from an identical twin.

### Sources of Hematopoietic Stem Cells
HSCs can be harvested from several anatomical compartments:
1.  **Bone marrow**: Historically the primary and richest store of HSCs.
2.  **[[Acute Myeloid Leukemia#Peripheral Blood|Peripheral blood]]**: Although peripheral blood naturally contains very few HSCs, they can be artificially mobilized from the bone marrow into the circulation by administering growth factors like Granulocyte colony-stimulating factor (G-CSF) or Granulocyte-macrophage colony-stimulating factor (GM-CSF).
3.  **Umbilical cord blood**: Easily available from newborn infants and serves as a rich source of primitive HSCs.

> [!warning] Diagram Alert
> Flowchart illustrating the extraction of HSCs from bone marrow, peripheral blood, and umbilical cord blood, followed by processing, cryopreservation, and infusion into the recipient.

### Indications for HSCT
HSCT is employed for a wide variety of neoplastic and non-neoplastic conditions. 

| Category of Disease | Specific Indications |
| :--- | :--- |
| **Red Blood Cell Disorders** | Severe aplastic anemia, Thalassemia major, [[Aplastic Anemia\|Fanconi anemia]], [[Sickle cell disease]], [[Pure red cell aplasia]] |
| **White Blood Cell Disorders** | [[Acute lymphoblastic leukemia]] (ALL), [[Acute myeloid leukemia]] (AML), [[Chronic myeloid leukemia]] (CML), Myelodysplastic syndromes, [[Myelofibrosis]], [[Hodgkin lymphoma]], [[Non-Hodgkin lymphoma]], [[Multiple myeloma]] |
| **Solid Tumors** | Germ cell tumors, [[Neuroblastoma]] |
| **Immunological Disorders** | Immune deficiency syndromes (e.g., [[Severe combined immunodeficiency]]), Severe autoimmune disorders (e.g., [[Scleroderma]], [[Systemic lupus erythematosus]]) |

### Pre-Transplant Conditioning
Before the infusion of donor stem cells, the recipient must be prepared via a conditioning regimen. The patient is irradiated or treated with high doses of [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]]. This serves two critical purposes:
1.  To destroy the patient's existing immune system and any residual [[Molecualr Basis of Cancer|cancer cells]].
2.  To "open up" specific niches in the bone marrow microenvironment that will nurture and support the engraftment of the new HSCs.

### Complications of HSCT
The complications of HSCT depend heavily on the type of transplant performed:
*   **Autologous transplantation**: Has fewer immunologic complications (no immune rejection against self) but carries a significantly higher rate of disease relapse.
*   **Allogeneic transplantation**: Has a lower rate of relapse (benefiting from a "graft-versus-tumor" effect) but is associated with severe immunologic complications, most notably [[Hematopoetic Stem cell Transplantation|Graft-versus-host disease]] (GVHD).

#### Graft-Versus-Host Disease (GVHD)
GVHD is a major, potentially fatal complication of allogeneic HSCT. It occurs when the immunologically competent cells in the donated marrow recognize the recipient's tissues as foreign and mount an immune attack against them. 

**Conditions Required for GVHD:**
For GVHD to develop, three specific criteria must be met:
1.  An **immunocompetent graft** (the donor tissue must contain viable, mature [[T lymphocytes]]).
2.  An **HLA mismatch** (major or minor) between the donor and the recipient, allowing the donor cells to recognize the host as foreign.
3.  An **immunosuppressed recipient** who is unable to mount a counter-immune response to destroy the grafted cells.

> **Mnemonic:** Remember **"TIM"** for the requirements of GVHD:
> **T**-cells in the graft (Immunocompetent graft)
> **I**mmunosuppressed host
> **M**ismatched HLA

**Pathogenesis of GVHD:**
The recipient receives bone marrow cells from the allogeneic donor. Immunocompetent T lymphocytes present in the donor marrow recognize the recipient's HLA antigens as foreign. Both **CD4+** and **CD8+** [[T cells]] become activated and directly attack the host tissues.

**Types of GVHD:**
1.  **Acute GVHD**: Occurs within days to weeks after the transplant. It causes considerable tissue damage mediated largely by cytokines rather than direct lymphocytic infiltration. The major clinical manifestations result from the involvement of the epithelia of the skin, gastrointestinal tract, and liver.
2.  **Chronic GVHD**: Occurs months to years following the transplant. It is a cell-mediated rejection characterized by progressive organ dysfunction, mononuclear infiltrates with plasma cells and [[Neutrophil Structure and Function|eosinophils]], and dense intimal fibrosis of arterioles leading to parenchymal ischemic injury. 

> [!warning] Diagram Alert
> Diagram showing the pathogenesis of GVHD, illustrating donor CD4+ and CD8+ T cells recognizing host HLA antigens and attacking host skin, liver, and GI tract.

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
