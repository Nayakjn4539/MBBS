---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 402
---
### Factors Influencing Allograft Rejection

The survival and acceptance of an allograft (a tissue or organ transferred between genetically non-identical members of the same species) depend on multiple immunological and genetic variables. The host's immune system acts as a physiological barrier to foreign tissues, leading to [[Keratoplasty#Graft Rejection|graft rejection]] if specific matching and immunosuppressive criteria are not met.

#### 1. Histocompatibility and Antigenic Similarity
The degree of histocompatibility (antigenic similarity) between the donor and the recipient is the most critical determinant of graft survival. 
*   **[[Major Histocompatibility Complex]] (MHC):** The most important transplantation antigens are the MHC molecules. In humans, this system is known as the Human Leucocyte Antigen (HLA) complex. The HLA antigens are glycoprotein cell-membrane antigens that strictly dictate acceptance or rejection.
*   **[[Blood Group Antigens]]:** The [[ABO blood group system]] and Rh blood group system (carbohydrate antigens on erythrocytes) also play a fundamental role in determining histocompatibility.

#### 2. Genetic Relationship (Type of Transplant)
The genetic distance between the donor and recipient directly influences the likelihood of an immune response:
*   **Autograft and Isograft (Syngeneic graft):** Transplants from the same individual or genetically identical individuals (like monozygotic twins). These are histocompatible and typically accepted.
*   **Allograft and Xenograft:** Transplants between non-identical members of the same species, or between different species, respectively. These are histoincompatible and generally rejected unless medical interventions are utilized.

#### 3. Prior Sensitization (Presence of Preformed Antibodies)
If a recipient has been previously exposed to foreign HLA antigens, they may have circulating alloantibodies. This pre-existing immunity leads to an immediate and vigorous rejection of the graft known as **hyperacute graft rejection**. 

**Mnemonic:** Remember the causes of prior sensitization with **BPT**:
*   **B** - Blood transfusions
*   **P** - Pregnancy (exposure to fetal/paternal antigens)
*   **T** - Transplantation (previous organ transplants)

#### 4. Immunological Memory (First vs. Second Set Response)
The history of exposure to the same donor's tissue drastically alters the speed and severity of rejection due to T cell memory and B cell memory:
*   **First set rejection:** Occurs when an allograft is transplanted to a recipient for the first time. It is an initial immune response causing graft necrosis and rejection over approximately 10 to 14 days.
*   **Second set rejection:** If a second allograft from the exact same donor is placed on the same recipient, it is rejected much faster (accelerated rejection) due to the robust and rapid recall response of the primed immune system.

#### 5. Pathways of Alloantigen Presentation
Rejection is principally a T cell-mediated immune response against alloantigens expressed on the graft. The method by which [[antigen presenting cells]] (APCs) display these antigens influences the nature of the rejection:
*   **Direct pathway:** The graft carries its own donor APCs (like [[dendritic cells]]). The recipient's [[helper T cells]] directly recognize the allogeneic MHC molecules on these donor APCs. This pathway is responsible for most cases of **acute graft rejection**.
*   **Indirect pathway:** The recipient's host APCs ingest graft cells, process the donor alloantigens, and present them via their own MHC molecules to recipient [[T cells]]. This pathway is primarily responsible for indolent, long-term **chronic graft rejection**.

> [!warning] Diagram Alert
> flowchart showing the direct vs. indirect pathways of alloantigen presentation leading to acute and chronic graft rejection, respectively

#### 6. Prophylactic and Immunosuppressive Therapy
To overcome natural rejection factors, medical intervention is mandatory to prolong graft survival:
*   **Pre-transplant Testing:** Conducting an ABO blood group compatibility testing and HLA typing prior to transplantation to ensure maximum histocompatibility.
*   **Immunosuppressive drugs:** Blocking the activation of alloreactive T cells is critical to prevent acute rejection. 

### Summary Table: Graft Rejection Types and Influencing Factors

| Type of Rejection | Timing | Primary Immunological Factor | Underlying Mechanism |
| :--- | :--- | :--- | :--- |
| **Hyperacute graft rejection** | Minutes to hours | Preformed antibodies | Antibodies target graft [[Mechanisms maintining Fluidity of Blood\|endothelial cells]] triggering rapid complement-mediated lysis and intravascular thrombosis. |
| **Acute graft rejection** | Days to weeks | T cell response & Alloantibodies | Direct pathway of alloantigen presentation activating cytotoxic T cells and causing tissue injury. |
| **Chronic graft rejection** | Months to years | Helper T cells & [[Cytokines]] | Indirect pathway leading to graft arteriosclerosis and progressive fibrosis. |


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
