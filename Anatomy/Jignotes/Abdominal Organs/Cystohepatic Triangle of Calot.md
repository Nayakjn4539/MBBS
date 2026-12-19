---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 649
---

# Cystohepatic Triangle of Calot

The **cystohepatic triangle**, widely (and often mistakenly) referred to in clinical practice as the **Triangle of Calot**, is a highly significant anatomical space located at the porta hepatis on the inferior surface of the gallbladder and liver. A thorough understanding of this region is critical for performing safe biliary surgeries. 

> [!warning] Diagram Alert
> boundaries and contents of the cystohepatic triangle of Calot

### Boundaries of the Triangle
The boundaries differ slightly depending on whether one refers to the classic anatomical description by Jean-François Calot or the modern surgical definition (the cystohepatic triangle).

#### Modern Surgical Definition (Cystohepatic Triangle)
*   **Superior Boundary:** The inferior surface of the right lobe of the liver (specifically Segment V).
*   **Medial Boundary:** The common hepatic duct.
*   **Lateral/Inferior Boundary:** The cystic duct.

### Original vs. Modern Triangle of Calot
| Feature | Original Calot's Triangle | Modern Cystohepatic Triangle |
| :--- | :--- | :--- |
| **Superior Border** | Cystic artery | Inferior surface of the liver |
| **Medial Border** | Common hepatic duct | Common hepatic duct |
| **Lateral Border** | Cystic duct | Cystic duct |
| **Clinical Use** | Historical anatomical definition | Standard landmark used in modern surgery |

### Contents of the Triangle
The cystohepatic triangle is bridged by a double layer of peritoneum (the mesentery of the cystic duct). When this peritoneal layer is carefully dissected, the following contents are revealed:
1.  **Cystic Artery:** Usually arises from the right hepatic artery and traverses the triangle to supply the gallbladder. It often divides into superficial and deep branches near the neck of the gallbladder.
2.  **Cystic Lymph Node:** Also known as the *Lymph node of Lund* or the *Sentinel node*. It is often enlarged in inflammatory conditions of the gallbladder (cholecystitis).
3.  **Autonomic Nerve Fibers:** Sympathetic and parasympathetic nerve fibers traveling to the gallbladder.
4.  **Connective Tissue:** A variable amount of adipose (fatty) and loose areolar connective tissue.
5.  **Anatomical Variations (Crucial for Surgery):** 
    *   Accessory bile ducts (e.g., Ducts of Luschka) crossing the triangle.
    *   Aberrant or accessory right hepatic arteries.

### Clinical and Surgical Significance

#### 1. Laparoscopic Cholecystectomy
The cystohepatic triangle is the most critical area of dissection during a [[cholecystectomy]] (surgical removal of the gallbladder). The surgeon must clear the fat and connective tissue within this triangle to conclusively identify the cystic duct and the cystic artery before ligating (clipping) and dividing them. Misidentification of the structures in this triangle is the leading cause of iatrogenic bile duct injuries.

#### 2. Moynihan's (Caterpillar) Hump
In some individuals, the right hepatic artery presents with a tortuous, looping course that descends into the cystohepatic triangle before giving off the cystic artery. This looped variant is known as a **Moynihan's hump** or **Caterpillar hump**. If the surgeon is unaware of this variation, the right hepatic artery can be accidentally clipped and severed instead of the cystic artery, leading to catastrophic bleeding or right liver lobe necrosis. 

#### 3. Calot's Node as a Diagnostic Marker
The cystic lymph node of Lund acts as the primary lymphatic drainage for the gallbladder. During acute cholecystitis, this "sentinel node" becomes highly inflamed, swollen, and vascularized. It can obscure the anatomy of the triangle, increasing the difficulty of surgical dissection. 

### Mnemonic
To remember the contents of the modern Cystohepatic Triangle, remember that it holds a **C-A-L-F**:
*   **C**ystic Artery
*   **A**utonomic nerves
*   **L**ymph node (of Lund)
*   **F**at and loose connective tissue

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
