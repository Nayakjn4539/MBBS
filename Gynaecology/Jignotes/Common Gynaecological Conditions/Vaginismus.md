---
status: pending
tags: []
subject: Gynaecology
topic: Common Gynaecological Conditions
up: 129
---
# Vaginismus

**Definition**
Vaginismus is a condition characterized by the **involuntary spasm** of the musculature surrounding the vaginal outlet (outer third of the vagina), specifically the **levator ani** and **bulbocavernosus** muscles.
*   It is often described as a **conditioned reflex** or a phobic avoidance response to the anticipation of pain or penetration.
*   This spasm makes sexual intercourse (penetration) difficult, painful, or impossible, despite the patient's desire to participate.

**Classification**
Vaginismus is generally classified into two types:
*   **Primary Vaginismus:** The woman has **never** been able to have pain-free sexual intercourse or tolerate vaginal penetration (e.g., tampon use, gynecological exam).
*   **Secondary Vaginismus:** The condition develops after a period of normal, pain-free sexual functioning. This is often acquired due to a precipitating factor such as trauma, infection, or surgery.

**Etiology**
The causes are often multifactorial, involving both psychological and physical components.

| Category | Causes/Associations |
| :--- | :--- |
| **Psychogenic** | • Fear of pain (most common)<br>• Anxiety regarding intercourse<br>• Past history of sexual abuse or trauma<br>• Strict religious or cultural upbringing regarding sex<br>• Relationship discord |
| **Organic (Physical)** | • Local lesions causing pain (which triggers the spasm reflex)<br>• [[Vulvovahinitis#Vulvovaginitis\|Vulvovaginitis]]<br>• [[Endometriosis]] (causing deep dyspareunia leading to secondary vaginismus)<br>• Rigid hymen or tender scar tissue (e.g., post-episiotomy) |

*Note:* Superficial Dyspareunia or vaginismus is usually due to local lesions in the vagina or is psychogenic in origin.

**Clinical Features**
*   **Unconsummated Marriage:** A common presentation in conservative societies.
*   **Dyspareunia:** Severe pain upon attempted penetration.
*   **Fear and Anxiety:** The patient may exhibit marked apprehension when vaginal examination is attempted.
*   **Reflex Action:** During examination, the patient may arch her back, adduct her thighs, and retreat to the top of the table to avoid contact.

**Differential Diagnosis**
It is crucial to differentiate vaginismus from other causes of superficial dyspareunia, particularly **Provoked Vestibulodynia (PVD)**.
*   **PVD vs. Vaginismus:** PVD is a chronic pain syndrome characterized by severe pain upon vestibular touch (allodynia). While pelvic muscle tone is often heightened in PVD, it is distinct from the involuntary spasm preventing entry seen in vaginismus. PVD is currently considered the most common cause of dyspareunia in tertiary clinics.

**Diagnosis**
Diagnosis is primarily clinical, based on history and physical examination.
1.  **History:** Detailed sexual history, including the nature of pain (superficial vs. deep), history of trauma, and psychological factors.
2.  **Inspection:** Careful inspection of the vulva to rule out organic lesions (e.g., ulcers, inflammation).
3.  **Examination:**
    *   A classic sign is the involuntary contraction of vaginal muscles preventing the insertion of a finger or speculum.
    *   *Caution:* A pelvic examination should be performed only with a definite indication and clear explanation, especially if there is a history of trauma.

**Management**
Treatment is often multidisciplinary, involving a gynecologist, physical therapist, and psychotherapist/sex therapist.

**1. Psychological Support and Education (PLISSIT Model)**
*   **Permission:** Validate the patient's problem.
*   **Limited Information:** Educate the patient about pelvic anatomy and the involuntary nature of the spasm. Correct misconceptions.
*   **Reassurance:** Explain that the condition is reversible and common.

**2. Desensitization Techniques**
This involves gradual exposure to vaginal touch and penetration to extinguish the conditioned reflex.
*   **Mirror Viewing:** Encouraging the patient to view her genitalia with a mirror to reduce anxiety and gain familiarity.
*   **Self-Touch:** Encouraging the patient to touch the area near the introitus.
*   **Vaginal Inserts/Dilators:**
    *   Prescribe a series of **graduated Vaginal Dilators** (glass or plastic inserts of increasing diameter).
    *   The patient starts with the smallest dilator and progresses to larger ones only when she is comfortable.
    *   **Patient Control:** Ideally, the patient inserts the dilator herself to maintain a sense of control. Once comfortable, she may allow her partner to assist.

**3. Physical Therapy**
*   **Pelvic Floor Relaxation:** Exercises to learn how to voluntarily relax the pelvic floor muscles (reverse Kegel exercises).
*   **Biofeedback:** Can be used to help patients visualize muscle tension and learn relaxation.

**4. Medical and Surgical Interventions**
*   **Lubricants:** Use of liberal lubrication (e.g., local anesthetic jelly like [[Lidocaine]] initially) to reduce friction and pain.
*   **Botulinum Toxin:** In refractory cases, injection of [[Botulinum Toxin]] into the pelvic floor muscles may be considered to paralyze the spastic muscles (though this is less common than behavioral therapy).
*   **Treatment of Underlying Pathology:** If organic causes like vaginitis or endometriosis are found, they must be treated concurrently.
*   **Psychiatry Referral:** For cases rooted in deep-seated anxiety, phobias, or past sexual trauma.

> [!warning] Diagram Alert
> A flowchart depicting the step-by-step desensitization protocol using vaginal dilators, starting from self-touch to partner-assisted insertion.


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
