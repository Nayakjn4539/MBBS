---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 610
---

### Herpes Keratoconjunctivitis

**Etiology**
*   **Primary Pathogens:** Herpes simplex virus type 1 (HSV-1) is the most frequent causative agent, though Herpes simplex virus type 2 (HSV-2) can also cause the disease.
*   **Classification:** These belong to the [[Herpesviridae]] family, specifically the Alphaherpesvirinae subfamily.

**Epidemiology and Clinical Significance**
*   In developed countries, HSV types 1 and 2 are the most common causes of infectious keratitis (an infection of the [[cornea]] that leads to corneal ulcers).
*   **Major Morbidity:** HSV-1 infection of the eye is the **second most common cause of corneal blindness** in the United States (surpassed only by ocular trauma). 

> [!warning] Diagram Alert
> illustration of the eye showing typical dendritic corneal ulcers and vesicular eruptions on the eyelid characteristic of herpes keratoconjunctivitis

**Clinical Features**
The infection predominantly involves only *one eye* (unilateral) and presents with a classic constellation of symptoms:
*   Red eye (hyperemia)
*   Moderately severe ocular pain
*   Excessive tearing
*   Decreased visual acuity
*   Photophobia (severe discomfort from bright lights)

**Disease Stages: Primary vs. Recurrent Infection**
Because HSV establishes a lifelong latent infection (typically residing in the trigeminal sensory ganglia for upper body infections), the clinical manifestations can be divided into primary and recurrent phases.

| Feature | Primary Keratoconjunctivitis | Recurrent Keratoconjunctivitis |
| :--- | :--- | :--- |
| **Incidence** | Less common (many primary infections are subclinical) | More common |
| **Presentation** | [[Conjunctivitis]] accompanied by a vesicular eruption on the eyelid | Mild ocular irritation and persistent photophobia |
| **Clinical Finding** | Can progress to severe corneal ulcers | May lead to progressive corneal scarring |
| **Predisposing Factors** | Initial viral exposure | Reactivation is highly prevalent in the immunocompromised |

**Pathogenesis and Complications**
*   The virus multiplies in the nuclei of the epithelial cells on the mucosal surface of the conjunctiva and cornea.
*   Continuous or recurrent viral replication leads to localized tissue destruction and subsequent corneal scarring.
*   If the infection spreads beyond the local ocular tissues to the central nervous system, it can cause frequently fatal herpes simplex encephalitis.

**Treatment**
Management heavily relies on the topical application of antiherpes agents that directly inhibit viral DNA synthesis in the infected ocular epithelial cells. 

*   **Primary Topical Drugs:**
    *   Trifluridine (Trifluorothymidine)
    *   [[Idoxuridine]]
    *   Vidarabine
    *   [[Cidofovir]]

*Mnemonic to remember topical agents for Herpes Keratoconjunctivitis:* 
**"I C TV"** (I See TV - fitting for an eye infection)
*   **I** – Idoxuridine
*   **C** – Cidofovir
*   **T** – Trifluridine
*   **V** – Vidarabine

*(Note: Oral or intravenous [[acyclovir]], [[valacyclovir]], or [[famciclovir]] may also be utilized if the infection is extensive, recurrent, or involves an immunocompromised host, but topical therapy remains a cornerstone for direct ocular involvement).*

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
