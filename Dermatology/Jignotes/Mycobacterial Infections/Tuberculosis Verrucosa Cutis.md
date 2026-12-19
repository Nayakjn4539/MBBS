---
status: pending
tags: []
subject: Dermatology
topic: Mycobacterial Infections
up: 67
---

# Tuberculosis Verrucosa Cutis

### Tuberculosis Verrucosa Cutis (TBVC)

**Tuberculosis verrucosa cutis** (also known as **anatomist's wart** or **warty tuberculosis**) is a localized, verrucous form of **reinfection tuberculosis**. It arises from the exogenous inoculation of **[[Mycobacterium tuberculosis]]** into the skin of a previously infected and/or sensitized individual who possesses a moderate to high degree of immunity against the bacillus.

#### Etiology and Risk Factors
*   **Mechanism:** Exogenous direct inoculation of **tubercle bacilli** through a minor abrasion or wound in the skin.
*   **Host Immunity:** Occurs in patients with moderate to high **[[Cell Mediated Immunity]]**.
*   **Occupational Hazard:** Highly prevalent among individuals who handle infected biological tissues, including physicians, **pathologists**, forensic experts (during autopsies), farmers, and butchers.
*   **Sites of Predilection:** Typically affects areas amenable to trauma, primarily the hands, fingers, and lower extremities. It can rarely present as diffuse **plantar keratoderma**.

#### Clinical Features
*   **Initial Presentation:** The disease begins as an asymptomatic, small, firm papule or **papulopustule** surrounded by an inflammatory areola at the inoculation site.
*   **Progression:** It expands centrifugally (in an annular or serpiginous pattern) through irregular peripheral extension.
*   **Mature Lesion:** Evolves into a single, indurated, **verrucous plaque** with a horny surface.
*   **Clefts and Fissures:** The warty surface is characteristically traversed by deep clefts and fissures that discharge **pus** or serous fluid and **keratinous material** upon compression.
*   **Central Healing:** Spontaneous resolution may occur in the center, leaving an area of atrophic scarring.
*   **Lymph Nodes:** **Lymphadenopathy** is rare; if present, it is typically due to secondary bacterial infection rather than the tuberculous process itself.

> [!warning] Diagram Alert
> visual flowchart of the progression of tuberculosis verrucosa cutis from a single papule to a large verrucous plaque with central scarring and peripheral expansion

#### Histopathology
A skin biopsy is essential to confirm the diagnosis and reveals distinct changes in both the epidermis and dermis:
*   **Epidermal Changes:** Marked **hyperkeratosis**, **hypergranulosis**, **acanthosis**, and **papillomatosis**.
*   **Inflammatory Infiltrate:** An acute inflammatory infiltrate is present in the epidermis, often forming **microabscesses** in the upper dermis.
*   **Dermal Granulomas:** The mid-dermis contains typical **tuberculoid granulomas** with a moderate amount of **caseation necrosis**.
*   **Bacilli Load:** **Acid-fast bacilli** are usually sparse and few in number, making them difficult to demonstrate.
*   **Fibrosis:** Marked dermal **[[fibrosis]]** is a consistent and prominent finding.

#### Differential Diagnosis
The primary differential diagnosis is **[[Human Papilloma Virus|Verruca vulgaris]]** (common warts). The distinguishing clinical features are highlighted below:

| Feature | Verruca vulgaris | Tuberculosis verrucosa cutis |
| :--- | :--- | :--- |
| **Number of lesions** | Usually multiple | Typically a single, isolated lesion |
| **Discharge** | Absent | Serous or purulent discharge from clefts |
| **Scarring** | Absent | Central scarring is characteristically present |
| **Induration** | Absent | Base is markedly indurated |

#### Management
Treatment primarily relies on standard **antituberculosis therapy** (ATT) which generally consists of a two-phase regimen:
1.  **Intensive Phase (8 weeks):** A combination of four drugs given daily on an empty stomach: **[[Isoniazid]]** (5 mg/kg), **[[Rifampicin]]** (10 mg/kg), **[[Ethambutol]]** (15 mg/kg), and **[[Pyrazinamide]]** (30 mg/kg).
2.  **Maintenance Phase (16 weeks):** A combination of two drugs given daily: **Isoniazid** (5 mg/kg) and **Rifampicin** (10 mg/kg).
*   **Surgical Intervention:** In certain cases with persistent, localized, well-circumscribed verrucous lesions, surgical excision may occasionally be required in conjunction with medical therapy.

> **Mnemonic for Tuberculosis Verrucosa Cutis:** **W.A.R.T.S.**
> *   **W**arty / Verrucous plaque
> *   **A**natomist's wart (occupational hazard for pathologists/butchers)
> *   **R**einfection in a sensitized host (high cell-mediated immunity)
> *   **T**rauma-prone sites (hands, fingers, lower extremities)
> *   **S**carring in the center with serous discharge from clefts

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
