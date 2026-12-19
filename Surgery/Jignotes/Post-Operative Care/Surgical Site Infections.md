---
status: pending
tags: []
subject: Surgery
topic: Post-Operative Care
up: 39.1
Date: 2026-05-15
Time: 08:52
video link:
---
# Surgical Site Infections (SSI)

Surgical Site Infections (SSI) are defined as infections that occur within 30 days of a surgical procedure, or within 1 year if a surgical implant or prosthesis is placed. They represent one of the most common postoperative complications and arise due to a combination of virulent bacterial entry, altered wound microenvironment, and compromised host defenses.

#### Classification of SSI by Depth
The Centers for Disease Control and Prevention (CDC) classifies SSIs into three distinct categories based on anatomical depth:
1. ** Superficial incisional SSI**: Occurs within 30 days of the operation and involves only the [[skin]] and subcutaneous tissue. It is characterized by purulent drainage, organisms isolated from the superficial tissue, or at least one localized sign of inflammation (erythema, pain, heat).
2. **Deep incisional SSI**: Occurs within 30 days (or 1 year if an implant is present) and involves deep soft tissues, specifically the [[fascia]] and muscle layers. It presents with purulent drainage from the deep incision, fascial dehiscence, or an identified deep abscess.
3. **Organ space SSI**: Occurs within 30 days (or 1 year with an implant) and involves anatomical structures or cavities manipulated during surgery. Presentation includes pus draining from an organ-space drain, or a deep abscess identified via imaging, reoperation, or histopathology.
#### Classification of Surgical Wounds & SSI Risk
The risk of developing an SSI correlates heavily with the degree of intraoperative contamination. 

| Wound Type                   | Description                                                                                                                   | Expected SSI Risk                 | Examples                                                                          |
| :--------------------------- | :---------------------------------------------------------------------------------------------------------------------------- | :-------------------------------- | :-------------------------------------------------------------------------------- |
| **Clean wound**              | Elective, primarily closed, uninfected. Respiratory, alimentary, or GU tracts are not entered. No break in sterile technique. | < 2% (1-5%)                       | Thyroidectomy, Hernioplasty, Breast surgery.                                      |
| **Clean-contaminated wound** | Controlled opening of a colonized body cavity (GI, biliary, respiratory) with minimal spillage.                               | Up to 30% (6-9% with antibiotics) | Appendicectomy (uncomplicated), elective [[cholecystectomy]].                     |
| **Contaminated wound**       | Acute non-purulent inflammation, major break in sterile technique, or gross spillage from hollow organs.                      | Up to 60% (13-20%)                | Perforated viscous, acute abdominal conditions, penetrating trauma < 4 hours old. |
| **Dirty wound**              | Purulent abscess, preoperative perforation, fecal contamination, or old trauma > 4 hours.                                     | > 60% (30-40%)                    | Fecal peritonitis, drained abscesses, neglected traumatic wounds.                 |

#### Pathogens and Microbiology
*   *Most common overall*: *[[Staphylococcus aureus]]* is the most common organism responsible for hospital-acquired wound infections.
*   *Other frequent organisms*: Gram-negative bacteria such as *[[Escherichia coli]]*, *[[Klebsiella]]*, *[[Pseudomonas aeruginosa]]*, and *Proteus*.
*   *Respiratory/droplet spread*: *Streptococcus pneumoniae* and viral pathogens.

#### Risk Factors for SSI
*   **Host Defenses (Patient Factors):** [[Diabetes mellitus]], extreme age (neonates or elderly), [[Obesity]], Hypoalbuminemia and Malnutrition, [[Hypoxia]], [[Immunosuppression]] (e.g., HIV, chronic steroid use, malignancy), and prolonged preoperative hospital stay.
*   **Microenvironment (Surgical Factors):** Presence of dead space or a hematoma, devitalized or necrotic tissue, foreign bodies (like meshes or implants), and compromised local blood supply.
*   **Procedural Factors:** Emergency operations, surgeries lasting longer than 2 hours, and a high ASA score (class 3, 4, or 5) strongly increase the risk.

#### Risk Assessment and Scoring Systems
Several validated indices are used to predict and evaluate SSI:
1. **NNIS Risk Index**: Allocates points (0-3) based on three factors: (1) Contaminated or dirty wound, (2) ASA score 3 or higher, (3) Operative duration exceeding the 75th percentile for that specific procedure.
2. **Southampton wound score**: Grades wound healing from Grade 0 (normal healing) to Grade 4 (presence of pus, deep infection, or tissue breakdown).
3. **ASEPSIS wound score**: A comprehensive scoring tool tracking daily wound progress. 
   * *Mnemonic for ASEPSIS criteria*: **A**dditional treatment (antibiotics/drainage), **S**erous discharge, **E**rythema, **P**urulent fluid, **S**eparation of deep tissues, **I**solation of bacteria, **S**tay prolonged (>14 days).

#### Prevention of SSI
**Preoperative Phase:**
*   **Skin preparation:** Preoperative skin washes with chlorhexidine decrease bacterial colonization significantly. 
*   **Hair removal:** Routine shaving increases infection rates due to microabrasions. If necessary, use a hair clipper immediately before surgery in the operating theater.
*   **Comorbidity optimization:** Treat existing remote infections and tightly control blood glucose before elective procedures.

**Intraoperative Phase:**
*   **Prophylactic antibiotics:** Must be administered 30–60 minutes before the skin incision to ensure peak tissue concentrations during the procedure. Redosing is required during prolonged operations.
*   **Temperature control:** Prevent hypothermia, as maintaining normothermia improves immune resistance against bacterial invasion.
*   **Surgical technique:** Absolute hemostasis, gentle tissue handling, obliteration of dead space, and avoiding excess tension on sutures.

**Postoperative Phase:**
*   **Antibiotic duration:** Postoperative systemic antibiotics should generally not be continued beyond 24 hours for prophylaxis, as longer durations do not reduce SSI rates and increase resistance.
*   **Oxygenation:** Enhancing oxygen delivery in the perioperative period facilitates neutrophil phagocytosis of microbes.

#### Management of Surgical Site Infections
*   **Source Control:** All infected material must be evacuated. Sutures or surgical clips should be immediately removed to allow free drainage of pus and infected hematomas.
*   **Wound debridement:** Aggressive surgical removal of all dead, devitalized, and necrotic tissue is mandatory to eliminate the bacterial breeding ground.
*   **Microbiology:** Infected fluid or pus must be sent for formal culture and sensitivity(C/S) prior to altering antimicrobial therapy.
*   **Antimicrobial Therapy:** Empirical broad-spectrum antibiotics are initiated based on likely local flora and then narrowed down once culture sensitivities are reported.
*   **Closure Strategy:** The wound is typically left open to heal by secondary intention, or secondary suturing (delayed primary closure) is performed once healthy granulation tissue forms and the infection has clinically resolved. 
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
