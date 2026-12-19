---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 277
---

# Clavicle

### General Features and Peculiarities
The clavicle (collarbone) is a modified long bone that extends laterally and almost horizontally at the root of the neck. It serves to support the shoulder, allowing the arm to swing clearly away from the trunk, and transmits the weight of the upper limb to the [[sternum]]. 

The clavicle exhibits several unique characteristics that differentiate it from other long bones in the human body:
*   It is the only long bone that lies horizontally.
*   It is subcutaneous throughout its entire length.
*   It is the first bone in the body to start ossifying.
*   It is the only long bone that ossifies in membrane (membranous ossification) rather than cartilage.
*   It is the only long bone that has two primary centers of ossification.
*   It lacks a medullary cavity.
*   It is occasionally pierced by the middle supraclavicular nerve.

### Side Determination and Anatomical Position
To determine the side to which a clavicle belongs, the following features are utilized:
*   **Ends:** The lateral end is flattened from above downwards, whereas the medial end is large and quadrilateral.
*   **Curvature:** The shaft is slightly curved and lies in a horizontal plane. The medial two-thirds are convex forwards, and the lateral one-third is concave forwards.
*   **Surfaces:** The inferior surface of the middle one-third presents a longitudinal groove (the subclavian groove).

**Anatomical Position:** The bone is placed almost horizontally such that the flattened end is directed laterally, the quadrilateral end is directed medially, and the forward convexity of the medial two-thirds faces anteriorly.

> [!warning] Diagram Alert
> superior and inferior views of the clavicle showing curvatures and bony landmarks

### Anatomical Parts and Gross Features
The clavicle consists of a shaft and two ends (lateral and medial).

#### 1. Lateral End (Acromial End)
*   The lateral end is flattened from above downwards.
*   It bears a facet that articulates with the acromion process of the [[scapula]] to form the [[acromioclavicular joint]].

#### 2. Medial End (Sternal End)
*   The medial end is large and quadrangular.
*   It articulates with the clavicular notch of the manubrium sterni to form the [[sternoclavicular joint]].
*   The articular surface extends to the inferior aspect to articulate with the first costal cartilage.

#### 3. Shaft
*   **Lateral One-Third:** Flattened from above downwards, presenting two borders and two surfaces. The anterior border is concave forwards, and the posterior border is convex backwards. The superior surface is subcutaneous, while the inferior surface presents the conoid tubercle and the trapezoid ridge.
*   **Medial Two-Thirds:** Cylindrical in shape and convex forwards.

### Muscle and Ligamentous Attachments

| Structure | Attachment Type | Location on Clavicle |
| :--- | :--- | :--- |
| **[[Deltoid]]** | Origin | Anterior border of the lateral one-third. |
| **Trapezius** | Insertion | Posterior border of the lateral one-third. |
| **[[Pectoralis major]]** | Origin | Anterior surface of the medial two-thirds. |
| **[[Sternocleidomastoid]]** (clavicular head) | Origin | Superior surface of the medial two-thirds (half of the rough surface). |
| **[[Subclavius]]** | Insertion | Subclavian groove on the inferior surface of the middle one-third. |
| **Coracoclavicular ligament** | Attachment | Conoid tubercle and trapezoid ridge on the inferior surface of the lateral one-third. |
| **Costoclavicular ligament** | Attachment | Inferior surface near the medial end. |
| **[[Clavipectoral fascia]]** | Attachment | Margins of the subclavian groove. |
| **[[Capsular ligament]] of acromioclavicular joint** | Attachment | Margin of the articular surface at the lateral end. |
| **Fibrous capsule of sternoclavicular joint** | Attachment | Margin of the articular surface at the medial end. |

> [!warning] Diagram Alert
> superior and inferior views of the clavicle mapping the origins and insertions of muscles and ligaments

### Joints and Weight Transmission
*   **Joints Formed:** The clavicle forms the sternoclavicular joint (a saddle-type joint) medially and the acromioclavicular joint (a plane-type joint) laterally.
*   **Weight Transmission:** The weight of the upper limb is transmitted to the clavicle via the lateral one-third through the coracoclavicular ligament. The weight is then transmitted through the medial two-thirds of the bone to the axial skeleton (sternum).
*   *Note:* The coraco-acromial ligament is **not** involved in weight transmission.

### Ossification
*   The clavicle is the first bone in the body to begin ossification. 
*   It primarily undergoes membranous ossification.
*   It has two primary centers of ossification.
*   The secondary ossification center (at the sternal end) appears late and typically fuses between the 18th to 19th year of life.

### Clinical Anatomy

#### Clavicle Fractures
*   The clavicle is the most commonly fractured bone in the human body. 
*   **Mechanism of Injury:** Fractures usually occur due to indirect violence, such as a fall on an outstretched hand.
*   **Most Common Site:** The fracture typically occurs at the junction of the medial two-thirds and the lateral one-third, which represents the weakest point of the bone where the two opposing curvatures meet.
*   **Displacement:** Following a fracture, the lateral fragment is displaced downwards by the weight of the upper limb, as the trapezius muscle alone is insufficient to support the entire weight of the limb.

#### Cleidocranial Dysostosis
*   This is a rare congenital condition characterized by a defect in membranous ossification.
*   The clavicles may be congenitally absent or imperfectly developed.
*   **Clinical Presentation:** The patient's shoulders droop significantly and can be approximated anteriorly in front of the chest due to the lack of the supportive clavicular strut.

> **Mnemonic for Muscle Attachments on Lateral 1/3rd:**
> **D**eltoid is **D**own in front (Anterior border)
> **T**rapezius is **T**oward the back (Posterior border)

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
