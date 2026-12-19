---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Liver
up: 321
---

# Mobilisation of Liver

### **Surgical Anatomy Relevant to Mobilisation**

The liver is fixed in the right upper quadrant by the hepatic veins and peritoneal ligaments. Mobilisation involves the systematic division of these attachments to access the liver parenchyma and vascular structures.

**Key Supporting Structures:**
*   **Glisson's capsule:** A connective tissue layer under the visceral peritoneum that envelops the liver and travels along portal tracts.
*   **Peritoneal Reflections (Ligaments):** These must be divided to rotate the liver.
    *   Left triangular ligament
    *   Right triangular ligament
    *   Falciform ligament
    *   Lesser omentum (Hepatogastric and Hepatoduodenal ligaments)

---

### **Steps of Liver Mobilisation**

The mobilisation is generally performed sequentially based on the intended resection or procedure.

#### **1. Anterior Mobilisation**
*   **Structure:** Falciform ligament.
*   **Anatomy:** Runs cephalad from the umbilicus to the interlobar fissure. Contains the ligamentum teres (remnant of the umbilical vein).
*   **Technique:** The ligament is divided. The cephalad leaves are divided to expose the **suprahepatic inferior vena cava (IVC)** within a thin fibrous sheath.

#### **2. Left Lobe Mobilisation**
*   **Structure:** Left triangular ligament.
*   **Technique:** This ligament, located on the superior surface of the left lobe, is divided.
*   **Result:** This separates the liver from the diaphragm and exposes the **left lateral wall of the inferior vena cava**.

#### **3. Right Lobe Mobilisation**
*   **Structure:** Right triangular ligament.
*   **Technique:** This ligament fixes the right lobe to the undersurface of the right hemidiaphragm. It is divided surgically.
*   **Result:** This allows the liver to be rotated to the left (medially), exposing the **retrohepatic space** and the **bare area** of the liver.

> [!warning] Diagram Alert
> Posterior view of the liver showing the arrangement of the coronary ligaments, triangular ligaments, and the bare area

---

### **Hilar Dissection (The Hepatic Pedicle)**

Safe mobilisation requires control of the structures entering the liver at the porta hepatis.

*   **Approach:** A standard [[cholecystectomy]] is usually performed first to identify landmarks.
*   **Hepatoduodenal Ligament:** The free edge of the lesser omentum contains the portal triad.
*   **Dissection Steps:**
    1.  Identify the Common Bile Duct (CBD) in the free edge (often facilitated by following the cystic duct).
    2.  Dissect tissue in the right free border.
    3.  Identify and sling the Portal Vein (posterior structure).
    4.  Mobilise the bile duct and Hepatic Artery forwards.
    5.  Identify the bifurcation of vessels and ducts at the base of the liver (Hilar plate).

**Anatomical Variations to Note:**
*   **Replaced Right Hepatic Artery:** Arises from the Superior Mesenteric Artery (SMA) and runs *posterior* to the bile duct (25% of population).
*   **Accessory Left Hepatic Artery:** Arises from the Left Gastric Artery in the lesser omentum (25% of population).

---

### **Vascular Control**

#### **1. Inflow Control: Pringle's Manoeuvre**
This is a critical step for controlling bleeding during liver trauma or elective resection.

*   **Definition:** Temporary occlusion of the hepatic inflow (Portal vein and Hepatic artery) by compressing the free edge of the lesser omentum (hepatoduodenal ligament).
*   **Technique:**
    *   A vascular clamp or digital pressure is applied at the Foramen of Winslow.
    *   This stops arterial and portal venous inflow.
*   **Limitations:**
    *   It does **not** control backflow bleeding from the hepatic veins or inferior vena cava.
    *   **Warm Ischaemia Time:** The liver can tolerate warm ischaemia for up to **45 minutes**.

> [!warning] Diagram Alert
> Illustration of the Pringle Manoeuvre showing a vascular clamp across the hepatoduodenal ligament

#### **2. Outflow Control (Total Vascular Exclusion)**
For major vascular injuries or complex resections involving the cava:
*   The liver is fully mobilised.
*   **IVC Occlusion:** Clamps are applied to the inferior vena cava above and below the liver (suprahepatic and infrahepatic).
*   This isolates the liver from the systemic venous circulation.,

---

### **Summary of Structures Involved in Mobilisation**

| Structure | Location | Effect of Division |
| :--- | :--- | :--- |
| **Falciform Ligament** | Anterior surface | Exposes suprahepatic IVC |
| **Left Triangular Ligament** | Superior surface (Left) | Mobilises left lobe from diaphragm |
| **Right Triangular Ligament** | Undersurface of diaphragm | Allows rotation of right lobe to left; exposes bare area |
| **Lesser Omentum** | Stomach to Porta Hepatis | Access to Hilar structures (Portal Triad) |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
