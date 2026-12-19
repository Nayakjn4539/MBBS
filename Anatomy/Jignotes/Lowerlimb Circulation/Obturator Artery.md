---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 837
---

# Obturator Artery

The obturator artery is a major blood vessel that primarily supplies the pelvic region and the medial (adductor) compartment of the thigh. 

#### Origin and Course
*   **Origin:** It arises as a branch from the anterior division of the [[Internal iliac artery]].
*   **Pelvic Course:** It runs downwards and forwards along the lateral wall of the pelvis. 
*   **Relations in the Pelvis:** 
    *   *Superiorly:* Obturator nerve.
    *   *Inferiorly:* Obturator vein. 
    *   *Medially:* It is crossed by the ureter and, in males, the ductus deferens.
    *   *Laterally:* Obturator fascia.
*   **Exit:** It leaves the pelvic cavity by passing through the upper part of the [[obturator foramen]] to enter the medial compartment of the thigh.

*Mnemonic for the arrangement of structures passing through the obturator foramen (from superior to inferior):* **NAV** (**N**erve, **A**rtery, **V**ein).

> [!warning] Diagram Alert
> course of the obturator artery from the internal iliac artery, passing through the obturator foramen, and dividing into its terminal branches in the medial compartment of the thigh

#### Branches and Distribution

The obturator artery gives off branches within the pelvis before dividing into its terminal branches as it exits the obturator foramen.

**1. Pelvic Branches**
| Branch | Description and Distribution |
| :--- | :--- |
| **Iliac Branches** | Supply the iliac fossa, underlying bone, and the iliacus muscle. They anastomose with the iliolumbar artery. |
| **Vesical Branch** | Runs medially to supply the urinary bladder (sometimes replacing the inferior vesical artery). |
| **Pubic Branch** | Ascends over the back of the pubis to anastomose with its contralateral fellow and with the pubic branch of the [[inferior epigastric artery]]. |

**2. Terminal Branches (in the Thigh)**
Upon reaching the upper margin of the obturator foramen, the artery bifurcates into two main terminal branches that form an arterial circle over the obturator membrane and supply the adductor muscles of the thigh.
| Branch | Description and Distribution |
| :--- | :--- |
| **Anterior (Medial) Branch** | Curves downward and forward along the anterior margin of the obturator membrane. Anastomoses with the posterior branch and the medial circumflex femoral artery. |
| **Posterior (Lateral) Branch** | Follows the posterior margin of the obturator membrane. Gives off a crucial **acetabular branch** that passes through the acetabular notch to supply fat in the acetabular fossa. It sends a small twig to the head of the femur along the round ligament, known as the foveolar artery. |

#### Anastomoses
*   **Muscular Network:** Both the anterior and posterior branches extensively anastomose with the medial circumflex femoral artery to supply the neighboring adductor muscles. 
*   **Pubic Anastomosis:** The pubic branch forms a critical communication with the inferior epigastric artery over the pubic bone.

#### Clinical Anatomy: The "Abnormal" Obturator Artery
The anastomosis between the pubic branch of the obturator artery and the pubic branch of the inferior epigastric artery holds immense surgical significance.

*   **Formation:** Occasionally, this anastomotic connection becomes grossly enlarged, resulting in the obturator artery appearing as a direct branch of the inferior epigastric artery instead of the internal iliac artery. This variant is termed the **abnormal obturator artery**.
*   **Safe vs. Dangerous Course:** 
    *   *Safe Position:* Usually, this abnormal artery passes *lateral* to the femoral canal, resting in contact with the femoral vein, making it safe during surgical procedures in this area.
    *   *Dangerous Position:* Sometimes, it courses along the *medial* margin of the [[femoral ring]], lying directly against the free margin of the lacunar ligament. 
*   **Surgical Risk:** In cases of a strangulated femoral hernia, a surgeon may attempt to widen the femoral ring by cutting the lacunar ligament. If a medially placed abnormal obturator artery is present, it is highly susceptible to being inadvertently severed, leading to severe and potentially fatal hemorrhage. 

> [!warning] Diagram Alert
> anatomy of the femoral ring illustrating the normal and dangerous "abnormal" course of the obturator artery around the lacunar ligament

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
