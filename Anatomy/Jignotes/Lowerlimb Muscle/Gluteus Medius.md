---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 891
---

# Gluteus Medius

### Gluteus Medius Muscle

The **Gluteus Medius** is a thick, fan-shaped muscle located in the gluteal region. It covers the lateral surface of the pelvis and hip joint, playing an essential role in stabilizing the pelvis during locomotion. 

#### Attachments

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the gluteal surface of the ilium, strictly between the anterior and posterior gluteal lines. It also takes origin from the fascia covering it. |
| **Insertion** | The muscle fibers converge into a tendon that inserts into an oblique ridge on the lateral surface of the greater trochanter of the femur. This ridge runs downwards and forwards. |

> [!warning] Diagram Alert
> posterior and lateral views of the right hip bone and proximal femur demonstrating the origin and insertion sites of the gluteus medius

#### Neurovascular Supply
*   **Nerve Supply:** Innervated by the superior gluteal nerve (root values L4, L5, S1).
*   **Blood Supply:** Primarily supplied by the deep branch of the superior gluteal artery. The distal portion of the muscle receives blood from the trochanteric anastomosis.

#### Actions
While conventionally known as a hip abductor, its most vital function is dynamic stabilization during the gait cycle.
*   **Pelvic Stabilization:** Its predominant action is acting as a pelvic stabilizer rather than purely a hip abductor. During the single-limb support (stance) phase of walking, it contracts to prevent excessive pelvic drop on the unsupported (swing) side.
*   **Abduction:** It is a powerful abductor of the thigh at the hip joint.
*   **Rotation:** The anterior fibers act as medial rotators of the thigh, whereas the posterior fibers contribute to lateral rotation.

#### Anatomical Relations
*   **Superficial:** The upper part is covered by gluteal fascia, while the lower and posterior parts are overlapped by the gluteus maximus.
*   **Deep:** The muscle covers the gluteus minimus. 
*   **Structures located deep to the gluteus medius:**
    *   superior gluteal nerve
    *   Deep branch of the superior gluteal artery
    *   Gluteus minimus muscle
    *   Trochanteric bursa of the gluteus medius (separating the tendon from the greater trochanter).

#### Clinical Anatomy

**1. Intramuscular Injections**
The gluteal region is a common site for intramuscular injections. To safely administer an injection and avoid injury to the major vessels and the [[sciatic nerve]], the injection must be given in the **upper lateral (anterosuperior) quadrant** of the gluteal region. The medication is deposited directly into the bulky bellies of the gluteus medius and gluteus minimus.

**2. Superior Gluteal Nerve Injury and Gait Abnormalities**
Paralysis or weakness of the gluteus medius (typically due to superior gluteal nerve injury) severely compromises pelvic stability. 
*   **Trendelenburg Sign:** When the patient stands on the affected limb, the pelvis droops on the normal, unsupported side.
*   **Lurching Gait:** To clear the opposite foot off the ground during the swing phase, the patient compensates by leaning their trunk laterally toward the paralyzed side, producing a lurching or compensated gait. 
*   **Waddling Gait:** If the paralysis is bilateral, the patient shifts their weight side-to-side with each step, leading to a characteristic waddling gait.

> **Mnemonic for Safe Gluteal Injections:** 
> **"IM injections are SAFE: S**uperior **A**nd **F**ar **E**xterior!**"**
> *(Injecting in the upper-outer quadrant prevents hitting the sciatic nerve in the lower-medial quadrant).*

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
