---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 404
---

# Immunosuppressive Therapy

Immunosuppressive agents are drugs or physical modalities designed to deliberately inhibit or suppress the immune response. They are primarily employed to prevent [[Keratoplasty#Graft Rejection|graft rejection]] following [[organ transplantation]] and to arrest the progression of various [[autoimmune diseases]].

> [!warning] Diagram Alert
> classification and mechanisms of action of immunosuppressive agents in preventing graft rejection

#### Classification of Immunosuppressive Agents
The agents used to improve graft survival and modulate the immune system fall into several distinct pharmacological and physical categories.

*   **Funny Mnemonic to remember the classes:** 
    **C**razy **C**ats **M**ake **A**ngry **M**ice **P**anic!
    *   **C**razy = **C**orticosteroids
    *   **C**ats = **C**alcineurin inhibitors
    *   **M**ake = **M**itotic inhibitors / Radiomimetics
    *   **A**ngry = **A**ntibodies
    *   **M**ice = **m**TOR inhibitors
    *   **P**anic = **P**hysical agents (X-irradiation)

| Class of Agent | Specific Drugs / Modalities |
| :--- | :--- |
| **Corticosteroids** | [[Prednisolone]], [[Hydrocortisone]] |
| **Calcineurin inhibitors** | [[Cyclosporine]], [[Tacrolimus]] |
| **Mitotic inhibitors / Antiproliferative agents / Radiomimetic drugs** | [[Azathioprine]], [[Cyclophosphamide]], [[Methotrexate]], Mycophenolic acid, Nitrogen mustard |
| **mTOR inhibitors** | [[Sirolimus]] (Rapamycin), [[Everolimus]] |
| **[[Monoclonal antibodies]] & Antilymphocytic serum** | OKT2 (mAb to CD2 molecule), OKT3 (mAb to CD3 molecule) |
| **Physical agents** | X-irradiation |

#### Detailed Pharmacology and Mechanisms

**1. Calcineurin Inhibitors**
*   **Cyclosporine:** Widely employed as an immunosuppressant in organ transplantation. It works by selectively inhibiting helper T-cell activity. Notably, it does *not* possess any antimitotic activity and lacks a direct cytotoxic effect on [[lymphocytes]].
*   **Tacrolimus:** Acts similarly to inhibit T-cell signaling pathways.

**2. Mitotic Inhibitors, Antimetabolites, and Radiomimetic Drugs**
*   These drugs are [[alkylating agents]] or metabolic antagonists that interfere with cellular division.
*   **Cyclophosphamide & Nitrogen mustard:** These are radiomimetic drugs that are highly effective at selectively preventing B cell replication. When cyclophosphamide is administered for three days following exposure to an [[antigen]], it completely suppresses the antibody response.
*   Other key agents include Azathioprine, Methotrexate, and Mycophenolic acid which halt the proliferation of immunologically competent cells.

**3. mTOR Inhibitors**
*   Drugs such as Sirolimus (also known as rapamycin) and Everolimus target the mammalian target of rapamycin (mTOR) pathway to suppress cell cycle progression in lymphocytes. 

**4. Corticosteroids**
*   Includes Prednisolone and hydrocortisone, which broadly suppress inflammatory and immune cascades.

**5. Antibody-Based Therapies**
*   **Monoclonal antibodies (mAb):** Target specific receptors on the T cell surface to deplete or block [[T-lymphocytes]].
    *   **OKT2:** Monoclonal antibody directed against the CD2 molecule.
    *   **OKT3:** Monoclonal antibody directed against the CD3 molecule.
*   **Antilymphocytic serum:** Polyclonal antibody preparations that broadly deplete lymphocytes.

**6. Physical Agents**
*   **X-irradiation:** Cytotoxic primarily to actively replicating cells; it has been historically utilized to prolong transplant survival.

#### Clinical Consequences and Complications
While immunosuppressive therapy is life-saving for organ transplant recipients and patients with severe autoimmune diseases, the deliberate suppression of the immune system carries profound risks.

*   **[[HIV  AIDS|Opportunistic Infections]]:** The expanded immunocompromised population is at a drastically increased risk for severe infections.
    *   *Viral:* Reactivation of endogenous latent viruses like Human cytomegalovirus (HCMV) can cause pneumonia, hepatitis, and severe gastrointestinal destruction (a major cause of death in bone marrow transplant recipients). 
    *   *Fungal:* Increased risk of opportunistic mycoses. 
*   **[[Xeroderma Pigmentosum#Malignancies|Malignancies]]:** [[Immunosuppression]] allows abnormal cells to escape immunological surveillance and proliferate.
    *   Organ transplant recipients are at a markedly increased risk of developing [[Epstein-Barr Virus|EBV]] and [[Human Papilloma Virus|HPV]] associated malignancies.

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
