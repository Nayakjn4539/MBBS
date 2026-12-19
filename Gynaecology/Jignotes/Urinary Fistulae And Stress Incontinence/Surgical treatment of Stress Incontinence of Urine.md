---
status: pending
tags: []
subject: Gynaecology
topic: Urinary Fistulae And Stress Incontinence
up: 259
---

# Surgical treatment of Stress Incontinence of Urine

### Surgical Management of Stress Urinary Incontinence (SUI)

Surgical intervention for Stress Urinary Incontinence is indicated when conservative measures (pelvic floor muscle training, weight loss, pessaries) have failed, or the condition significantly impacts the patient's quality of life. The primary goal is to restore the normal anatomical support of the urethrovesical junction or to increase urethral resistance.

The surgical procedures can be broadly classified based on the approach and the mechanism of action.

---

### I. Anterior Vaginal Repair (Anterior Colporrhaphy)

Historically the standard approach, but now largely replaced due to low long-term success rates.

*   **Procedure:** Kelly’s Plication.
*   **Technique:** Plication of the pubocervical fascia beneath the bladder neck to elevate it and buttress the posterior urethra.
*   **Indication:** Currently reserved primarily for patients requiring cystocele repair who do not have significant stress incontinence.
*   **Success Rate:** Low long-term success (35–65%); rarely cures SUI effectively over time.

---

### II. Retropubic Urethropexy (Colposuspension)

These procedures elevate the bladder neck and are performed via an abdominal incision (laparotomy) or laparoscopically.

#### A. Marshall-Marchetti-Krantz (MMK) Operation
*   **Mechanism:** Elevation of the bladder neck.
*   **Technique:** The paraurethral tissue at the level of the bladder neck is sutured to the periosteum of the posterior surface of the symphysis pubis.
*   **Approach:** Suprapubic/Retropubic space.
*   **Complication:** **Osteitis pubis** is a specific and painful complication associated with this procedure. Due to this, it has been largely replaced by the Burch procedure.

#### B. Burch Colposuspension
*   **Status:** Considered the "Gold Standard" for open surgeries before the advent of mid-urethral slings.
*   **Technique:** The paravaginal fascia (endopelvic fascia) at the level of the bladder neck is sutured to the Cooper’s ligament (iliopectineal ligament).
*   **Approach:** Retropubic space (Space of Retzius). Can be performed as an open surgery or **Laparoscopic colposuspension**.
*   **Success Rate:** Long-term cure rates are approximately 70–90%.
*   **Indication:** Often selected when a patient requires laparotomy or hysterectomy for other indications (e.g., uterine fibroids, [[endometriosis]]).

> [!warning] Diagram Alert
> Depiction of Burch Colposuspension showing sutures anchoring paravaginal fascia to Cooper's Ligament versus MMK operation anchoring to Symphysis Pubis

---

### III. Suburethral Slings

These operations place a strap of material under the urethra to provide support. They are currently the most common surgeries for SUI.

#### A. Traditional Slings
*   **Material:** Used autologous fascia (e.g., rectus fascia, fascia lata).
*   **Technique:** The sling is placed at the bladder neck and anchored to the rectus fascia.
*   **Indication:** Often reserved for recurrent SUI or Intrinsic Sphincter Deficiency (ISD).

#### B. Mid-Urethral Slings (MUS) / Tension-Free Tapes
These use synthetic polypropylene mesh placed at the mid-urethra rather than the bladder neck. They are minimally invasive.

**1. Tension-free Vaginal Tape (TVT)**
*   **Technique:** A mesh tape is passed vaginally in a U-shaped manner under the mid-urethra, passing through the retropubic space to exit behind the abdominal wall.
*   **Mechanism:** Kinks the urethra during increased intra-abdominal pressure.
*   **Risk:** Passage of needles through the retropubic space carries a risk of bladder perforation, bowel injury, or vascular injury. Intraoperative cystoscopy is mandatory to rule out bladder injury.

**2. Transobturator Tape (TOT)**
*   **Technique:** The tape is passed through the obturator foramen, avoiding the retropubic space.
*   **Advantages:** Significantly reduces the risk of bladder and bowel injury compared to TVT.
*   **Mechanism:** Provides a hammock-like support; the tape lies more horizontally than the U-shape of the TVT.

> [!warning] Diagram Alert
> Comparison of TVT (U-shape retropubic path) and TOT (Horizontal path through obturator foramen)

| Feature | Tension-free Vaginal Tape (TVT) | Transobturator Tape (TOT) |
| :--- | :--- | :--- |
| **Trajectory** | Retropubic (U-shaped) | Transobturator (Horizontal) |
| **Anatomical landmark** | Space of Retzius | Obturator Foramen |
| **Bladder Injury Risk** | Higher (Cystoscopy required) | Lower |
| **Visceral Injury Risk** | Potential risk (Bowel) | Minimal |
| **Voiding Dysfunction** | Slightly higher risk | Lower risk |

---

### IV. Urethral Bulking Agents

*   **Indication:** Primarily for **Intrinsic Sphincter Deficiency (ISD)** where the urethra functions like a rigid pipe. Also used in patients unfit for major surgery.
*   **Agents:** Glutaraldehyde cross-linked bovine collagen, silicone particles, carbon beads, calcium hydroxylapatite.
*   **Technique:** Material is injected periurethrally or transurethrally under cystoscopic guidance to narrow the proximal urethra and improve coaptation.
*   **Durability:** Effects often diminish over time; repeat injections may be necessary.

---

### V. Artificial Urinary Sphincter

*   **Indication:** Severe SUI, usually resulting from ISD, where other surgeries have failed.
*   **Mechanism:** A fluid-filled cuff compresses the urethra. A pump located in the labia is used to deflate the cuff for voiding.

---

### VI. Needle Suspension Procedures (Historical)

*   **Examples:** Pereyra procedure, Stamey procedure.
*   **Outcome:** High recurrence rates (5-year success <50%); **no longer recommended**.

---

### Summary of Surgical Choices

| Clinical Scenario | Preferred Surgical Approach |
| :--- | :--- |
| **Standard SUI (Hypermobility)** | Mid-urethral Sling (TVT or TOT) or Burch Colposuspension. |
| **SUI + Abdominal Surgery (e.g. Hysterectomy)** | Burch Colposuspension or Sling. |
| **Intrinsic Sphincter Deficiency (ISD)** | Retropubic Sling, Bulking Agents. |
| **Patient Unfit for Surgery** | Bulking Agents. |

**Mnemonic for Complications of MMK Procedure:**
**M**arshall **M**archetti **K**rantz causes **M**ajor **M**usculoskeletal **K**ick (**Osteitis Pubis**).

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
