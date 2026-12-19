---
status: pending
tags: []
subject: Gynaecology
topic: Instruments In Gynaecology
up: 349
---

# Instruments for Dilatation of Cervix

Cervical dilatation is a prerequisite for most intrauterine procedures. The instruments used to achieve this can be broadly classified into **metallic dilators** (for rapid dilatation) and **osmotic dilators** (for slow, gradual dilatation).

> [!warning] Diagram Alert
> Drawing of Hegar's dilator showing the double-ended curved rod and the numbering on the shaft

### 1. Uterine Sound
Before using specific dilators, the uterine sound is often the first instrument passed through the cervical canal.
*   **Description:** It is an olive-pointed, graduated, malleable, metallic instrument.
*   **Role in Dilatation:** It acts as a **first dilator** of the cervical canal.
*   **Primary Uses:** 
    *   Determines the position of the [[uterus]] (anteverted or retroverted).
    *   Measures the length of the uterine cavity (uterocervical length) to prevent perforation during subsequent instrumentation.
    *   Detects foreign bodies (e.g., [[Family Planning Methods|IUCD]]).

### 2. Metallic Dilators
These are used for **rapid dilatation** of the cervix under anesthesia.

#### A. Hegar's Dilator
This is the most standard and commonly used dilator in gynecological practice.
*   **Description:**
    *   It is a solid metallic rod, slighty curved near the tip and tapering towards the end.
    *   It is **double-ended**, with each end having a different diameter.
    *   The curve facilitates introduction into the angled cervical canal.
    *   **Sizing:** The dilators are arranged in a series. The difference in diameter between two successive sizes (or ends) is usually **1 mm**. They are often numbered (e.g., 1/2, 3/4, up to 12/16 etc.) indicating the diameter in millimeters.
*   **Technique of Use:**
    *   Held with a **pen-holding grip** (thumb and index finger) to minimize force and allow tactile feedback.
    *   Inserted gently in the direction of the uterine axis (determined by the sound).
    *   Dilatation is started with the smallest size that enters easily, progressively moving to larger sizes.
    *   Undue force should never be applied. If resistance is met, the operator should return to the smaller size and wait before retrying.
*   **Uses:**
    *   Prior to **Dilatation and Curettage ([[Dilatation and Curettage#Dilatation and Curettage|Dilatation and Curettage]])** for incomplete abortion, dysfunctional uterine bleeding, or endometrial biopsy.
    *   Prior to **Suction Evacuation ([[National Family Welfare Program|MTP]])** or vesicular mole evacuation.
    *   Removal of intrauterine polyps (endometrial/fibroid).
    *   Diagnosis and treatment of cervical stenosis.

#### B. Other Metallic Dilators
While Hegar's is the prototype, other variations exist:
*   **Fenton’s / Pratt’s Dilator:** Usually double-ended but lighter and with a longer taper than Hegar's, allowing for more gradual dilatation.
*   **Hawkins-Ambler Dilator:** A single-ended dilator with a disc guard to prevent accidental over-insertion and perforation.
*   **Purandare’s MTP Dilators:** Specifically designed with a guard for use during Medical Termination of Pregnancy.

### 3. Osmotic Dilators (Slow Dilatation)
These agents absorb moisture from the cervical secretions and expand, causing gradual, atraumatic dilatation. They are particularly useful when the cervix is firm/unripe or when wide dilatation is required.

#### A. Laminaria Tent
*   **Description:** It is made from the dried stalks of the seaweed *Laminaria digitata* (a hygroscopic material).
*   **Mechanism:** When introduced into the cervical canal, it absorbs local secretions and swells up to **3–5 times** its original diameter over **12–24 hours**.
*   **Advantages:** 
    *   Causes slow, physiological softening and dilatation.
    *   Reduces the risk of cervical incompetence or injury compared to forceful rapid dilatation.
*   **Uses:**
    *   **Cervical ripening** prior to induction of labor or abortion.
    *   Pre-operative preparation for second-trimester termination (MTP).
    *   Management of missed abortion or intrauterine fetal death (IUFD) where the cervix is closed.
*   **Procedure:**
    *   Inserted under aseptic conditions.
    *   Multiple tents can be placed side-by-side if necessary.
    *   Removed after 12–24 hours, followed by evacuation.

### 4. Pharmacological Dilators
Though not "instruments," these are crucial in modern practice for cervical softening and dilatation.
*   **[[Misoprostol]] (PGE1):** Administered vaginally or orally 3–4 hours prior to surgery to soften the cervix and facilitate mechanical dilatation.
*   **Dinoprostone (PGE2):** Available as a gel for cervical ripening.

### Summary of Uses for Cervical Dilatation
| Indication | Procedure |
| :--- | :--- |
| **Diagnostic** | Hysteroscopy, Endometrial Biopsy, D&C for AUB/Infertility |
| **Therapeutic** | Suction Evacuation (MTP, Mole), Removal of Polyps/IUCD, Cervical Stenosis |
| **Obstetric** | Induction of labor (Cervical ripening) |

### Complications of Cervical Dilatation
1.  **[[Uterine Perforation]]:** The most serious complication, often caused by applying force against a resistant internal os or misjudging the uterine position (e.g., retroverted uterus).
2.  **Cervical Injury:** Lacerations or creation of a false passage (track).
3.  **Cervical Incompetence:** Resulting from forceful or excessive dilatation, leading to future habitual abortions.
4.  **Ascending Infection:** Introducing vaginal flora into the uterine cavity.
5.  **Vaso-vagal Shock:** Due to sudden stretching of the cervix (can be minimized by paracervical block).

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
