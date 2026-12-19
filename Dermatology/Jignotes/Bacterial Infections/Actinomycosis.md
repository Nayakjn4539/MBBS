---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 57
---

# Actinomycosis

### Etiology and Microbiology
Actinomycosis is a chronic, granulomatous infectious disease caused by Actinomyces species, most notably Actinomyces israelii. 
*   **Microbiological Characteristics**: They are anaerobic, gram-positive, filamentous bacteria.
*   **Pathogenesis**: These organisms are not environmental; they naturally colonize the mouth, colon, and urogenital tract of humans as normal flora. Infection is endogenous and typically occurs when a mucosal breach allows the bacteria to invade deep tissues.

### Risk Factors
The disease predominantly affects **middle-aged men**. Key predisposing conditions that lower local or systemic resistance include:
*   Poor dental hygiene (especially in alcoholics).
*   [[Diabetes mellitus]].
*   Systemic [[immunosuppression]].

### Clinical Features and Variants
The hallmark of Actinomycosis across all body sites is the development of firm, indurated nodules or plaques that gradually break down to form draining sinuses. The purulent exudate discharged from these tracts classically contains yellow sulfur granules (macroscopic bacterial colonies). 

The disease is classified anatomically into four main variants:

| Variant | Characteristics and Pathogenesis |
| :--- | :--- |
| **Cervicofacial Actinomycosis** | The most common clinical form, colloquially known as "lumpy jaw". Usually follows dental infections or extractions. The [[mandible]] is affected four times more frequently than the [[maxilla]]. Deep tissue invasion can lead to underlying periostitis or osteomyelitis. |
| **Abdominal Actinomycosis** | Commonly develops following a ruptured appendix or a gastrointestinal surgical procedure. The infection extends outward from the gut, eventually forming draining sinuses on the overlying abdominal skin. |
| **Thoracic Actinomycosis** | Usually results from aspiration of oropharyngeal secretions. A primary lung infection progressively burrows outward, spreading directly to the thoracic wall. |
| **Pelvic Actinomycosis** | Arises in the pelvis and urogenital tract, historically associated with prolonged use of intrauterine devices (IUDs). |

> [!warning] Diagram Alert
> Illustration showing the clinical progression of cervicofacial actinomycosis from an initial indurated plaque over the mandible to the development of complex draining sinus tracts discharging yellow sulfur granules.

### Treatment and Management
Management of Actinomycosis requires a combination of prolonged antimicrobial therapy and surgical intervention.

*   **Medical Therapy**: 
    *   *First-line*: High-dose intravenous [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]] (10–20 MU/day) for 1 month, followed by 4–6 g/day of oral penicillin for an additional 2 months to ensure lasting results. 
    *   *Alternatives*: For penicillin-allergic patients or mixed infections, effective alternatives include [[ampicillin]], [[erythromycin]], [[tetracyclines]], ceftriaxone, and [[clindamycin]].
*   **Surgical Therapy**: Surgical incision, thorough drainage, and aggressive excision of devitalized tissue are critical adjunctive measures to penetrate the fibrotic walls and clear the infection.

> **Mnemonic for Actinomycosis:**
> Think of **SNAP** to remember the absolute basics:
> **S** - **Sulfur granules** in the exudate.
> **N** - **Normal flora** (endogenous infection from mouth/colon/urogenital tract).
> **A** - **Anaerobic, gram-positive, filamentous bacteria**.
> **P** - **Penicillin G** (drug of choice for a prolonged period).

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
