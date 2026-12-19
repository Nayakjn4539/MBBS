---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 51
---

# Erysipelas

Erysipelas is an acute, superficial non-follicular pyoderma characterized by marked inflammation of the skin. It is closely related to [[cellulitis]], which affects deeper tissues, and the two conditions frequently coexist.

> [!warning] Diagram Alert
> cross-section of skin comparing erysipelas in the upper dermis and superficial lymphatics to cellulitis in the deeper dermis and subcutaneous tissue

#### Anatomy and Level of Infection
*   **Target Level:** The infection is localized to the upper half of dermis and the superficial lymphatics. 

#### Etiology and Pathogenesis
The causative organisms typically enter the skin through a superficial break, such as a thorn prick, a surgical wound, or areas of web intertrigo.

| Organism | Clinical Context |
| :--- | :--- |
| **Group A Streptococci** (*S. pyogenes*) | The most common etiologic agent overall. |
| **[[Staphylococcus aureus]]** | A less frequent cause of typical erysipelas. |
| **Group B streptococci** (*S. agalactiae*) | Seen in neonates (causing facial erysipelas or [[orbital cellulitis]]) and postpartum adults (causing abdominal erysipelas or perineal erysipelas). Prevalent in patients with [[diabetes mellitus]], neurologic impairment, and cirrhosis. |

#### Predisposing Risk Factors
Several local and systemic factors compromise the skin barrier or local immunity, making a patient susceptible to both primary and chronic recurrent erysipelas.
*   **Local Factors:** [[lymphedema]], venous stasis, [[tinea pedis]] (causing interdigital skin breaks), prior lymphadenectomy, saphenous phlebectomy, knee prosthetic surgery, and local irradiation.
*   **Systemic Factors:** obesity, alcoholism, diabetes mellitus, and generalized [[Acquired Immunodeficiency Syndrome|immunodeficiency]].

#### Clinical Features
*   **Morphology:** Presents as a well-defined, indurated, and erythematous plaque. The sharply marginated borders clearly separate infected from normal skin.
*   **Symptoms:** The affected area is notoriously swollen, tender, and intensely painful. 
*   **Systemic Signs:** Patients frequently present with sudden onset of severe malaise and pyrexia (fever). 
*   **Sites of Predilection:** The lower extremities (legs) are by far the most common site of infection. 

*Mnemonic to remember the presentation of Erysipelas:*
**ERYSIPELAS**
**E**rythematous, indurated plaque
**R**aised, sharply marginated border
**Y**ields extreme pain and tenderness
**S**treptococcus pyogenes (Group A) is the main culprit
**I**mmunodeficiency, obesity, and alcoholism are risks
**P**yrexia and severe malaise
**E**lephantiasis nostras is a chronic complication
**L**ower extremities are the most common site
**A**ntibiotics (Penicillin/Cephalexin) are the mainstay of treatment
**S**uperficial dermis and lymphatics are affected

#### Complications
*   **Elephantiasis Nostras**: Recurrent bouts of bacterial lymphangitis and erysipelas cause destruction and obstruction of the major lymphatic channels. Over time, this leads to a permanent, hypertrophic [[fibrosis]] and chronic lymphedema known as elephantiasis nostras.

#### Treatment and Management
Management focuses on eradicating the bacterial infection and addressing underlying predisposing factors (such as controlling tinea pedis or reducing edema) to prevent recurrences.

| Disease Severity | Recommended Medical Management |
| :--- | :--- |
| **Mild / Outpatient** | Empiric therapy with oral [[dicloxacillin]] or cephalexin for 5 days. |
| **Severe / Inpatient** | Intravenous crystalline penicillin G (1 to 2 million units every 4 hours) for 2 to 3 days, followed by daily intramuscular procaine penicillin (8 to 10 lacs) for a requisite period. |
| **Chronic Recurrent** | Long-term suppression with small maintenance doses of oral cephalexin or penicillin. |
| **MRSA Suspected** | Use antibiotics like [[clindamycin]], trimethoprim-sulfamethoxazole, [[doxycycline]], or [[linezolid]]. |

*   **Supportive Therapy:** Compression therapy and leg elevation are highly beneficial to decrease lymphedema and aid in preventing recurrences.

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
