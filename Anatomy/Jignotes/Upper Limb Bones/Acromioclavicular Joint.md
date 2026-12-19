---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 293
---

# Acromioclavicular Joint

The acromioclavicular joint is a critical articulation of the shoulder girdle that connects the appendicular skeleton to the axial skeleton (via its continuation with the [[clavicle]] and [[sternoclavicular joint]]). 

#### Type of Joint
It is a **plane synovial joint** formed between the lateral end of the clavicle and the [[scapula]].

#### Articular Surfaces
*   **Clavicular facet:** The lateral or acromial end of the clavicle features a narrow, oval articular surface.
*   **Acromial facet:** The medial margin of the acromion process of the scapula bears a corresponding articular facet.
*   *Note:* Both articular surfaces are covered by [[fibrocartilage]] rather than typical hyaline cartilage. The joint is approximately plane, but either surface may be slightly convex while the other is reciprocally concave.

#### Intra-articular Disc
*   The cavity of the acromioclavicular joint is subdivided by an intra-articular articular disc made of fibrocartilage.
*   This disc is often incomplete and may have perforations in it, functioning to compensate for the slight incongruity between the articulating surfaces.

> [!warning] Diagram Alert
> coronal section of the acromioclavicular joint showing the articular disc and the coracoclavicular ligament components

#### Ligaments of the Joint
The bones are held together by a fibrous capsule and several key ligaments. However, the intrinsic joint capsule is relatively weak, relying on extrinsic ligaments for true structural stability.

1.  **[[Capsular ligament]] (Fibrous capsule):** Surrounds the articular margins of the joint and is reinforced superiorly and inferiorly.
2.  **Acromioclavicular ligament:** A strong band that reinforces the superior aspect of the fibrous capsule.
3.  **Coracoclavicular ligament:** This is an accessory ligament but serves as the **main bond of union** between the scapula and the clavicle. It is a very powerful structure that provides the primary stability to the acromioclavicular joint, preventing the acromion from being driven under the clavicle. It transmits the weight of the upper limb to the clavicle.
    *   It is divided into two distinct parts:
        *   **Conoid ligament (Conoid part):** The posteromedial, cone-shaped portion attached to the conoid tubercle of the clavicle.
        *   **Trapezoid ligament (Trapezoid part):** The anterolateral, quadrilateral portion attached to the trapezoid line of the clavicle.

> **Mnemonic for the Coracoclavicular Ligament Parts:**
> **C**onoid is **C**loser to the midline (medial); **T**rapezoid is **T**oward the outside (lateral).

#### Neurovascular Supply

| Feature | Anatomical Structures |
| :--- | :--- |
| **Arterial Supply** | • suprascapular artery <br> • thoracoacromial artery (acromial branch) |
| **Nerve Supply** | • lateral supraclavicular nerve |

#### Movements
The acromioclavicular joint permits passive gliding and rotational movements that accompany the macroscopic movements of the shoulder girdle.
*   **Associated Movements:** Elevation, depression, protraction, retraction, and lateral/medial rotation of the scapula.
*   It functions in coordination with the sternoclavicular joint to allow the scapula to remain closely applied to the chest wall regardless of the position of the upper limb.

#### Clinical Anatomy

*   **Acromioclavicular Dislocation (Shoulder Separation):** 
    *   Because the acromioclavicular joint is highly sloped and its intrinsic capsule is weak, severe downward trauma to the tip of the shoulder can tear the joint capsule and the coracoclavicular ligament. 
    *   This causes the clavicle to dislocate upwards and override the acromion process, making the lateral end of the clavicle abnormally prominent under the skin.
*   **Clavicular Fracture vs. Dislocation:** 
    *   The coracoclavicular ligament is significantly stronger than the acromioclavicular joint itself. Therefore, severe blunt force is more likely to fracture the clavicle medial to the coracoclavicular ligament than to tear the ligament. 
    *   If a clavicular fracture occurs medial to this ligament, the "shoulder" droops downward due to the unsupported weight of the upper limb.
*   **Degenerative Changes:** Due to high repetitive stress, the acromioclavicular joint can undergo severe osteoarthritic and degenerative changes with age, frequently presenting as a painful condition during overhead abduction of the [[shoulder joint]].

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
