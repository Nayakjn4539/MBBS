---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 175
---

### Rabies Vaccine

**Overview**
[[Rabies]] is a fatal viral zoonotic disease transmitted to humans primarily through the bites, scratches, or licks of rabid animals (such as dogs, bats, cats, monkeys, etc.) on non-intact skin or mucous membranes. Because there is no specific cure once clinical symptoms appear, timely [[Measles containing vaccine#Post-Exposure Prophylaxis|post-exposure prophylaxis]] ([[HIV  AIDS|PEP]]) using the rabies vaccine and rabies immunoglobulin is life-saving.

### Categories of Rabies Exposure and Post-Exposure Prophylaxis
The [[World Health Organization#World Health Organization|World Health Organization]] ([[WHO]]) categorizes animal exposures into three types to guide appropriate prophylaxis:

| Exposure Category | Type of Contact | Recommended PEP |
| :--- | :--- | :--- |
| **Category I** | Touching or feeding animals; animal licks on intact skin. | None (if reliable case history is available). |
| **Category II** | Nibbling of uncovered skin; minor scratches or abrasions without bleeding. | Minor wound management + Antirabies vaccine. |
| **Category III** | Single or multiple transdermal bites or scratches; licks on broken skin; contamination of mucous membranes by saliva. | Severe wound management + Antirabies vaccine + Rabies immunoglobulin (RIG). |

*Note: If the offending animal is a pet dog or cat, it should be kept under observation. If the animal remains healthy throughout a 10-day observation period, the rabies vaccine regimen may be discontinued.*

### Types of Rabies Vaccines
Modern rabies vaccines are safe and effective inactivated tissue culture vaccines. The traditional neural tissue vaccine is obsolete and no longer recommended. The common types include:
*   Human diploid cell vaccine (HDCV)
*   Purified chick embryo cell vaccine (PCECV)
*   Purified duck embryo cell vaccine (PDEC)
*   Purified Vero cell rabies vaccine (PVRV)

### Post-Exposure Prophylaxis (PEP)
**1. Wound Management**
Immediate and thorough flushing and washing of the wound for 15 minutes with soap and water, followed by an antiseptic (like povidone-iodine), is the most crucial first step to physically remove the [[rabies virus]].

**2. [[principles of immmunization|Active Immunization]] (Rabies Vaccine)**
*   **Dose:** 1 mL or 0.5 mL per dose, depending on the specific vaccine brand (e.g., 0.5 mL is used for PVRV).
*   **Route and Site:** Given via intramuscular injection (IM) in the anterolateral aspect of the thigh in infants and toddlers, or the deltoid region in older children and adults. *The vaccine should never be administered in the gluteal region* due to poor absorption.
*   **Schedules:**
    *   **WHO Standard Schedule:** 5 doses given on days 0, 3, 7, 14, and 28.
    *   **IAP 2019 Recommendation (Shortened regimens):** 4 doses administered as either:
        *   1 site IM on days 0, 3, 7, and a fourth dose between days 14 and 28.
        *   *Alternative:* 2 sites IM on day 0, followed by 1 site IM on days 7 and 21.

**3. [[Passive Immunization]] (Rabies Immunoglobulin)**
Indicated for all **Category III** bites. It provides immediate neutralizing antibodies during the window before the body starts producing its own antibodies in response to the vaccine.
*   **Human Rabies Immunoglobulin (HRIG):** 20 U/kg.
*   **Equine Rabies Immunoglobulin (ERIG):** 40 U/kg.
*   **Administration:** As much of the calculated dose as possible should be locally infiltrated into and around the wound. Any remaining volume is injected intramuscularly at a site distant from where the rabies vaccine was given (e.g., gluteal region).
*   **Rabies Human Monoclonal Antibody (RHMAB):** A newer, safe alternative to RIG (e.g., Rabishield). It is administered with the first dose of the vaccine (and can be given as late as the 7th day of the vaccine course).

### [[Rabies#Pre-Exposure Prophylaxis|Pre-Exposure Prophylaxis]]
Pre-exposure vaccination is recommended for individuals at an increased risk of encountering the virus.
*   **Indications:** Children heavily exposed to pets at home, veterinary healthcare personnel, animal handlers, and travelers venturing into highly endemic areas (e.g., for trekking).
*   **Schedule:** 1 site IM injection on days 0 and 7.

### Management of Re-exposure
If an individual who has previously completed a full pre-exposure prophylaxis or post-exposure prophylaxis series gets bitten again:
*   **Vaccine:** Only 2 booster doses are required, given on **days 0 and 3**.
*   **Rabies Immunoglobulin (RIG):** *Not required* for re-exposure treatment, regardless of the severity of the bite.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise management of animal bite based on WHO categories, depicting wound care, vaccine administration timeline, and RIG infiltration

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
