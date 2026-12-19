---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1089
---
# Parotid Duct

### Parotid Duct (Stenson’s Duct)

The parotid duct, also widely known as **Stenson's duct**, is the primary excretory duct of the [[parotid gland]]. It is a thick-walled, fibrous tube that transports saliva from the gland into the oral cavity. 

#### Dimensions and Origin
*   **Length:** Approximately 5 cm (2 inches).
*   **Thickness:** Thick-walled with a narrow lumen (about 3 mm in diameter). 
*   **Origin:** It emerges from the middle of the anterior border of the parotid gland.

#### Course and Pathway
1. **Superficial Course:** After emerging from the gland, it runs horizontally forwards and slightly downwards across the superficial surface of the masseter muscle.
2. **Medial Turn:** Upon reaching the anterior border of the masseter, it turns sharply inwards (medially) at a nearly 90-degree angle.
3. **Penetration:** It pierces the structures of the cheek to gain access to the oral cavity. 

> [!warning] Diagram Alert
> course of the parotid duct from the parotid gland to the oral cavity showing its relations on the masseter and the structures it pierces

#### Relations on the Masseter Muscle
While resting on the masseter, the duct is sandwiched between specific neurovascular structures:

| Position | Related Structures |
| :--- | :--- |
| **Superiorly** | Accessory parotid gland, Transverse facial artery and vein, Upper buccal branch of the [[facial nerve]] |
| **Inferiorly** | Lower buccal branch of the facial nerve |

#### Structures Pierced 
To enter the oral cavity, the parotid duct pierces four structures sequentially from superficial to deep:

| Order of Piercing | Structure |
| :--- | :--- |
| **1** | Buccal pad of fat |
| **2** | Buccopharyngeal fascia |
| **3** | [[buccinator muscle]] |
| **4** | Mucous membrane of the oral cavity |

> **Mnemonic for Structures Pierced:** 
> **B**ig **B**oys **B**uy **M**ilk
> **B**uccal pad of fat, **B**uccopharyngeal fascia, **B**uccinator, **M**ucous membrane.

*Note: As the duct pierces the buccinator muscle, it runs an oblique course forwards for a short distance between the muscle and the mucous membrane. This oblique passage acts as a **valve**, preventing the inflation of the duct during blowing (e.g., playing a trumpet or blowing up a balloon).*

#### Termination
The duct ultimately opens into the **vestibule of the mouth** upon a small papilla. This opening is located exactly opposite the crown of the **upper second molar tooth**.

#### Surface Marking
The parotid duct can be marked on the surface of the face using a straight line drawn between two specific points:
*   **Point 1:** The lower border of the tragus of the ear.
*   **Point 2:** A point midway between the ala of the nose and the red margin of the upper lip.
*   *Marking:* The **middle one-third** of this line anatomically corresponds to the parotid duct.

#### Clinical Anatomy
*   **Parotid Calculi (Sialolithiasis):** Stones can occasionally form and lodge within the parotid duct. This causes severe, spasmodic pain in the cheek that worsens during chewing or looking at food (especially citrus, like lemon juice) due to the stimulated, blocked salivary secretions.
*   **Palpation:** The duct can be clinically palpated by asking the patient to tightly clench their teeth (which makes the masseter taut). The duct can be rolled against the firm anterior border of the masseter muscle.
*   **Retrograde Infection:** A parotid abscess or parotitis can occasionally develop via ascending retrograde bacterial infection from the oral cavity traveling up the parotid duct.
*   **Sialography:** A diagnostic imaging procedure where a radio-opaque contrast medium is injected into the duct's opening inside the mouth to visualize the ductal architecture and locate potential blockages or fistulas.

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
