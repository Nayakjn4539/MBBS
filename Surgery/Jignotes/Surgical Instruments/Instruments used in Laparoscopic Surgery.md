---
status: pending
tags: []
subject: Surgery
topic: Surgical Instruments
up: 489
---
# Instruments used in Laparoscopic Surgery

Laparoscopic surgery, also known as **minimal access surgery**, requires specialized instrumentation designed to be inserted through small incisions (ports) to perform procedures within the abdominal cavity. These instruments are typically long, insulated, and designed for precision.

## 1. Access Instruments
These are used to gain entry into the peritoneal cavity and establish pneumoperitoneum (insufflation of the abdomen with $CO_2$) to create a working space.

### Veress Needle
A spring-loaded needle used for the **closed method** of creating pneumoperitoneum.
*   **Structure**:
    *   Outer cannula: Has a sharp beveled tip for cutting through tissues.
    *   Inner stylet: Blunt and spring-loaded. It retracts when resistance is met (e.g., passing through the abdominal wall) and springs forward once the resistance is lost (entering the peritoneal cavity).
*   **Function**: The blunt tip protrudes beyond the sharp edge upon entering the cavity, protecting internal viscera from injury.
*   **Safety Checks**:
    *   **Drop Test**: A drop of saline placed on the hub of the needle should be sucked in if the needle is correctly positioned in the negative-pressure peritoneal cavity.
    *   **Aspiration Test**: Aspiration should yield nothing (no blood or bowel content).

### Trocars and Cannulas (Ports)
These provide the portal for the insertion of the telescope and other instruments.
*   **Standard Ports**: Available in various sizes, commonly **5 mm**, **10 mm**, and **12 mm**.
*   **Types of Trocar Tips**:
    1.  **Sharp/Bladed**: Cutting tip. Inserted blindly in the closed technique. Risk of vascular or visceral injury.
    2.  **Blunt (Hasson’s Trocar)**: Used for the **open technique** (Hasson’s technique). The abdomen is opened under vision, and the blunt trocar is inserted. Safest method, especially in patients with previous abdominal surgeries/adhesions.
    3.  **Bladeless (Dilating/Optiport)**: Dissects tissue rather than cutting. Some allow insertion of the telescope inside the trocar to visualize layers during entry (optical entry).

> [!warning] Diagram Alert
> Drawing of a Veress needle showing the spring mechanism and a Trocar/Cannula assembly

---

## 2. Hand Instruments
Laparoscopic hand instruments are generally long, with a handle, a shaft (insulated), and a working jaw.

### Maryland Dissector
*   **Appearance**: Curved jaws with transverse serrations, resembling a curved hemostat or artery forceps.
*   **Function**:
    *   **"Workhorse"** of laparoscopic surgery.
    *   Used for fine dissection (separating tissues).
    *   Can be used for electrocautery (monopolar) if connected.
    *   Useful for creating windows around vessels (e.g., cystic duct).

### Graspers
Used to hold and manipulate tissues.
*   **Atraumatic Graspers**: Fenestrated or non-toothed jaws. Used for handling delicate structures like the **bowel** or **gallbladder**.
*   **Traumatic/Toothed Graspers**: Have teeth for a firm grip. Used on tissues that are being removed or are robust (e.g., grasping the gallbladder fundus for retraction).
*   **Babcock Forceps**: Similar to open Babcock's but long; used for holding tubular structures like the fallopian tube or appendix.

### Scissors
*   **Metzenbaum Scissors**: Curved blades, used for cutting tissues. Can be connected to monopolar diathermy for coagulation while cutting.
*   **Hook Scissors**: Specialized scissors for hook diathermy and cutting.

### Needle Holders
*   Similar to open needle holders but with long shafts.
*   Jaws may be straight or curved.
*   Handle often has a locking mechanism to hold the needle firmly during **intracorporeal suturing**.

---

## 3. Energy Sources and Hemostasis
Devices used to cut tissue and control bleeding.

### Monopolar Electrosurgery
*   **Hook (L-hook)**: Commonly used for dissection and coagulation (e.g., dissecting the gallbladder from the liver bed). The heel of the hook is used to lift tissue away from vital structures before burning.
*   **Spatula**: Flat electrode used for coagulation and blunt dissection.

### Advanced Energy Devices
*   **Harmonic Scalpel (Ultrasonic Shears)**:
    *   **Mechanism**: Uses ultrasonic vibrations (20,000–55,000 Hz) to denature proteins and cut tissue.
    *   **Advantages**: Precise cutting, minimal lateral thermal spread, can cut through scar tissue, no electric current passes through the patient.
*   **Ligasure (Vessel Sealer)**:
    *   **Mechanism**: Bipolar energy + pressure. Fuses collagen and elastin in vessel walls.
    *   **Capacity**: Can seal vessels up to **7 mm** in diameter.
*   **Thunderbeat**: Combines both ultrasonic and bipolar energy.

### Clips and Staplers
*   **Titanium Clips**: Applied using a clip applicator. Used to occlude small ducts and vessels (e.g., cystic duct, cystic artery).
*   **Linear Staplers (Endo-GIA)**: Used for transecting bowel or appendix. Simultaneously cuts and staples tissue.

---

## 4. Miscellaneous Instruments

### Suction and Irrigation Cannula
*   Used to suck out blood/smoke and irrigate the field with saline to clear the view.
*   Often has a trumpet valve or two-way tap system.

### Retrieval Bags (Endobags)
*   Sterile bags introduced through a port.
*   Used to house the resected specimen (e.g., gallbladder, appendix) before extraction to prevent **port-site infection** or seeding of malignant cells.

### Telescopes (Laparoscopes)
*   Rigid endoscopes containing a rod-lens system.
*   **Sizes**: 10 mm (standard) and 5 mm.
*   **Angles**:
    *   **0°**: Straight view.
    *   **30°**: Angled view (most common). Allows the surgeon to see "around corners" and provides better depth perception by rotating the camera.

---

## Mnemonics for Laparoscopic Entry
**"V-OPEN"**
*   **V**eress needle (Closed entry)
*   **O**pen technique (**H**asson's)
*   **P**orts (Primary and secondary)
*   **E**levation of abdominal wall (essential for Veress insertion)
*   **N**itrous oxide (rarely used now, $CO_2$ is standard)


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
