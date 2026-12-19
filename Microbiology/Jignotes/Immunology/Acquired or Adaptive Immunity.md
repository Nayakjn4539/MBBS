---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 330
---
# Acquired or Adaptive Immunity

### [[Acquired Immunity]] (Adaptive Immunity)

Acquired immunity (or [[adaptive immunity]]) is the resistance acquired by an individual during their lifetime following exposure to a microbial infection or foreign substance. 

#### Key Characteristics
*   **Specificity:** Host cell receptors of acquired immunity are highly specific for a particular microbial [[antigen]].
*   **Genetic Recombination:** Receptors such as T cell receptors and B cell immunoglobulin receptors are encoded by genes produced through somatic recombination of gene segments. 
*   **Memory:** Unlike [[innate immunity]], the adaptive system mounts a faster and stronger response upon subsequent exposure to the same pathogen.

> [!warning] Diagram Alert
> flowchart showing the classification of acquired immunity into active and passive, and further subdivided into natural and artificial with examples

---

### Major Arms of Acquired Immunity

**1. Humoral Immune Response (Antibody-Mediated Immunity)**
*   Mediated by [[Antibody]] produced by activated [[B lymphocytes]] (which differentiate into plasma cells).
*   Provides primary defense against extracellular pathogens and helps neutralize viral antigens circulating free or present on host cell surfaces.

**2. Cell-Mediated Immune Response (CMI)**
*   Mediated by sensitized [[T-lymphocytes]].
*   **Mechanism of Action:** 
    *   [[Antigen Presenting Cells|Antigen-presenting cells]] (APCs), such as [[macrophages]], process parasitic/microbial antigens and present the antigenic peptides to T helper cells.
    *   APCs secrete [[Cytokines|interleukin-1]] (IL-1) which activates resting T helper cells.
    *   Activated T helper cells differentiate into Th-1 cells and Th-2 cells.
    *   Th-1 cells secrete interleukin-2 (IL-2) and interferon gamma (IFN-$\gamma$).
    *   IL-2 activates cytotoxic T cells and [[natural killer cells]] (NKs), which produce perforin and granzyme to form pores and lyse target cells.
*   **Clinical Significance:** CMI is the primary defense against intracellular parasitism (e.g., *[[Mycobacterium tuberculosis]]*, *[[Mycobacterium leprae]]*), fungal infections, and viral infections.

---

### Classification of Acquired Immunity

Acquired immunity is broadly classified into **[[Active Immunity]]** and **[[Passive Immunity]]**, which are further subdivided into natural and artificial categories.

#### A. Active Immunity
Resistance developed by an individual toward an antigenic stimulus where the host's immune system is actively involved. It leads to the production of immunologically active [[T cells]], [[B cells]], and specific Antibody. It often fails to develop if the host is immunocompromised.

1.  **Natural Active Immunity:** Acquired by natural subclinical or clinical infections.
    *   *Example:* Long-lasting immunity developing after recovery from a *[[measles virus]]* infection or smallpox.
2.  **Artificial Active Immunity:** Develops following exposure to an immunogen artificially via vaccination. 
    *   *Examples:* Administration of live vaccines (e.g., BCG, oral polio), killed vaccines (e.g., rabies vaccine), or toxoids (e.g., tetanus toxoid, diphtheria toxoid).

#### B. Passive Immunity
Resistance conferred by the administration of ready-made antibodies. The host's immune system does not actively participate.

1.  **Natural Passive Immunity:** Achieved through the transplacental transfer of maternal IgG antibodies to the fetus.
2.  **Artificial Passive Immunity:** Conferred by the injection of antiserum or pre-formed antibodies. 
    *   *Examples:* Human antitetanus serum (ATS), convalescent sera (e.g., for measles), or pooled human gammaglobulin.

> **Mnemonic to remember Active vs. Passive Immunity:**
> *   **A**ctive = **A**ntigen exposure directly causes **A**ntibody production (takes time, lasts long).
> *   **P**assive = **P**re-formed antibodies are **P**assed to the host (fast action, short lifespan).

---

### Comparison of Active and Passive Immunity

| Feature | Active Immunity | Passive Immunity |
| :--- | :--- | :--- |
| **Production** | Produced actively by the immune system. | Received passively by the host; host immune system does not participate. |
| **Induction** | Induced by infection or by contact with immunogens (vaccines). | Conferred by administration of ready-made Antibody. |
| **Onset of Action** | Effective only after a lag period (time required for generation of antibodies). | Effective immediately. |
| **Duration of Protection** | Long-lasting and effective protection. | Protection is short-lived and less effective. |

---

### Other Types of Immunity

**1. Adoptive Immunity**
*   A special type of cell-mediated immune response that develops following the injection of immunologically competent T-lymphocytes or their extracts. 
*   These active extracts are known as transfer factor.
*   **Therapeutic Use:** Attempted as treatment in conditions where CMI is low, such as in lepromatous leprosy.

**2. Local Immunity (Mucosal Immunity)**
*   Immunity provided at the site of entry, such as the gut mucosa or nasal mucosa.
*   Induced by natural infection or live viral vaccines administered orally/intranasally.
*   Primarily mediated by a special class of immunoglobulins known as secretory IgA, which are produced locally by plasma cells.

**3. [[Tetanus (General and Neonatal)|Herd Immunity]]**
*   The overall resistance of a community or population against an infectious agent.
*   Develops following effective vaccination programs against diseases such as diphtheria, pertussis, measles, mumps, and polio.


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
