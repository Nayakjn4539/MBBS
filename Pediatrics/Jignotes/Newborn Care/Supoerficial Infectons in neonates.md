---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 138
---

# Supoerficial Infectons in neonates

### Omphalitis (Umbilical Infection)
**Definition & Etiology**
Omphalitis is a bacterial infection of the umbilical stump characterized by redness, induration, or purulent discharge. It is primarily caused by unclean handling during delivery or the application of unhygienic substances to the umbilical cord. If left untreated, it can rapidly progress to life-threatening [[neonatal sepsis]].

**Clinical Classification and Management**
*   **Mild/Local Infection**: 
    *   *Signs*: Erythema extending to **less than 1 cm** of the surrounding skin, with absolutely no signs of systemic involvement. 
    *   *Treatment*: Clean the area with an antiseptic solution. Apply 0.5% gentian violet paint to the umbilicus four times a day until the redness completely subsides.
*   **Severe Infection**:
    *   *Signs*: Erythema extending to **more than 1 cm** of the surrounding skin OR the presence of any signs of systemic sepsis (e.g., lethargy, poor feeding, temperature instability).
    *   *Treatment*: This is a medical emergency. Initiate immediate local treatment alongside broad-spectrum intravenous antibiotics (e.g., [[ampicillin]] and [[gentamicin]]).

> [!warning] Diagram Alert
> Flowchart detailing the stepwise assessment and management of Omphalitis based on the extent of erythema and presence of systemic signs

### Skin Pustules and Pyoderma
**Definition & Etiology**
Cutaneous infections in neonates usually present as pus-filled lesions (pustules), bullous impetigo, or [[folliculitis]]. They are most commonly caused by *[[Staphylococcus aureus]]* and *beta-hemolytic streptococci*. These lesions typically occur in skin creases where dirt and moisture accumulate, such as the thigh folds, axillae, and the back of the neck.

**Clinical Management**
*   **Mild (< 10 lesions & no systemic signs)**: Wash the area gently with soap and water to remove crusts. Apply topical [[mupirocin]] or [[fusidic acid]] ointment. Alternatively, 0.5% to 1.0% gentian violet paint can be applied twice daily for 5 days.
*   **Severe (> 10 lesions or signs of sepsis)**: A larger number of lesions or the presence of systemic signs mandates a full investigation for neonatal sepsis (e.g., Methods for detection of bacteraemia, [[lumbar puncture]]) and the initiation of systemic antibiotics (e.g., [[cloxacillin]] or co-amoxiclav). 

### [[Ophthalmia Neonatorum]] (Neonatal Conjunctivitis)
**Definition**
Any [[conjunctivitis]] with purulent discharge occurring within the first 28 days of life. It must be carefully distinguished from benign "sticky eyes" (which has mucoid discharge without conjunctival injection or lid edema and is managed simply by cleaning with warm water/saline).

**Etiology and Timing**
Use the mnemonic **"C-G-C-H"** to remember the common causes based on their typical onset time:
*   **C**hemical: 1st day (Historically due to silver nitrate prophylaxis; now rare).
*   **G**onococcal: 2–4 days.
*   **C**hlamydial: 4–10 days.
*   **H**erpes Simplex: 1–2 weeks.

**Specific Types and Management**
| Type of Infection | Causative Organism | Clinical Features | Treatment |
| :--- | :--- | :--- | :--- |
| **Gonococcal conjunctivitis** | *[[Neisseria gonorrhoeae]]* | Severe purulent discharge, intense lid edema, chemosis. Can lead to rapid corneal ulceration and blindness. | Medical emergency. Requires combined intravenous ceftriaxone and [[Antimicrobials\|topical antibiotics]]. It is a notifiable disease. |
| **[[Chlamydial conjunctivitis]]** | *[[Chlamydia trachomatis]]* | Mild to moderate lid edema and purulent discharge. Risk of subsequent [[pneumonia]]. | Oral [[erythromycin]] (to clear nasopharyngeal colonization) + topical erythromycin ointment. |
| **Herpetic conjunctivitis** | *[[Herpes simplex virus]]* | Watery discharge, conjunctival injection, dendritic corneal ulcers. | Topical 3% acyclovir ointment. Systemic intravenous acyclovir if disseminated. |
| **General Bacterial** | *Staphylococcus aureus*, *Streptococcus pneumoniae* | Purulent discharge, localized inflammation. | Topical antibiotic eye drops (e.g., [[chloramphenicol]] or [[ciprofloxacin]]). |

### Oral Thrush (Neonatal Candidiasis)
**Definition & Etiology**
A fungal infection of the [[oral cavity]] caused by *[[Candida albicans]]*. It is frequently seen in healthy newborns but can also be secondary to prolonged antibiotic therapy or immunocompromised states.

**Clinical Features**
*   Presents as soft, creamy white or yellow, curd-like patches on the buccal mucosa, tongue, and palate.
*   **Key Differentiation**: Normal milk coating on the tongue can be easily wiped away. True thrush lesions are firmly adherent and leave hemorrhagic points (a raw, bleeding base) when forcibly scraped off.

**Management**
*   Apply nystatin drops, clotrimazole mouth paint, or 0.25% gentian violet directly to the lesions four times a day after feeds.
*   Treatment should continue for a total of 5 days or until the lesions completely resolve. 
*   Mother's breasts (if breastfeeding) and all feeding utensils (if formula feeding) must be evaluated and properly sterilized to prevent re-infection.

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
