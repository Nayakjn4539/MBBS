---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 261
---

# Development of Penis

### The Indifferent Stage of External Genitalia (Weeks 3–6)
The development of the [[penis]] begins from an indifferent stage where the external genitalia are morphologically identical in both male and female embryos. 
*   **Formation of Cloacal Folds:** During the 3rd week of development, mesenchymal cells from the primitive streak migrate around the cloacal membrane to form elevated margins known as cloacal folds. 
*   **Formation of the Genital Tubercle:** Cranially, the right and left cloacal folds fuse in the midline to form a midline elevation called the genital tubercle.
*   **Subdivision of Folds:** By the 6th week, the urorectal septum divides the cloacal membrane into an anterior urogenital membrane and a posterior anal membrane. Consequently, the cloacal folds are divided into anterior urethral folds and posterior anal folds.
*   **Genital Swellings:** A second pair of elevations called genital swellings (or labioscrotal swellings) appear lateral to the urethral folds.

> [!warning] Diagram Alert
> diagram showing the indifferent stage of external genitalia with the genital tubercle, urethral folds, and genital swellings

### Phallic Growth and Differentiation
In male embryos, the secretion of fetal androgens (testosterone) by the testes drives the masculinization of the indifferent genitalia.
*   **Elongation into Phallus:** The genital tubercle rapidly elongates and becomes cylindrical. At this stage, it is referred to as the phallus. 
*   **Formation of the Glans:** As the phallus undergoes great enlargement to form the penis, its distal end becomes clearly distinguishable as the glans penis by the development of a demarcating groove called the coronary sulcus.
*   **Prepuce Formation:** The foreskin or prepuce forms through a reduplication and ingrowth of the ectoderm covering the distal portion of the phallus.

### Development of the Penile Urethra
The formation of the urethra within the penis involves complex epithelial-mesenchymal interactions and occurs in two distinct phases (endodermal and ectodermal).

#### 1. Formation of the Spongy (Penile) Urethra (Endodermal)
*   **Urethral Plate:** The endodermal lining of the phallic part of the urogenital sinus proliferates and grows into the phallus as a solid plate of cells known as the urethral plate. 
*   **Urethral Groove:** The central cells of this solid plate break down, converting the plate into a longitudinal depression on the ventral surface of the penis, called the definitive urethral groove. This groove is flanked by the definitive urethral folds.
*   **Fusion of Urethral Folds:** The urethral folds grow towards each other and fuse in the ventral midline. This fusion progresses from caudal to cranial, enclosing the groove to form a tubular structure—the greater part of the penile urethra (or spongy urethra).
*   **Median Raphe:** The external line of fusion of these folds forms the median raphe on the ventral aspect of the penis.

#### 2. Formation of the Terminal Urethra (Ectodermal)
*   The endodermal urethra formed by the fusion of the urethral folds does not extend into the glans penis. 
*   Instead, an ectodermal cord of cells invaginates from the tip of the glans.
*   This solid cord subsequently canalizes (hollows out) to meet and become continuous with the endodermal spongy urethra, forming the external urethral meatus.

> [!warning] Diagram Alert
> cross sections showing the formation of the urethral plate, urethral groove, and the fusion of the urethral folds to form the penile urethra

### Development of the Scrotum
While the penis forms, the paired genital swellings enlarge, move medially, and fuse with each other in the ventral midline to form the [[scrotum]]. 

> **Mnemonic for Male External Genitalia Derivatives!**
> Remember **T**he **F**unny **S**nake:
> *   **T**ubercle → **T**ip of penis (glans penis)
> *   **F**olds → **F**loor of the urethra (ventral penile urethra)
> *   **S**wellings → **S**crotum

### Table of Homologies: Male vs. Female Derivatives
| Indifferent Embryonic Structure | Male Derivative | Female Derivative |
| :--- | :--- | :--- |
| **Genital tubercle** | Penis (specifically Glans penis & Corpora cavernosa) | [[Clitoris]] (Glans clitoridis) |
| **Urethral folds** (Urogenital folds) | Ventral aspect of penis (enclosing the penile urethra) | Labia minora |
| **Genital swellings** (Labioscrotal swellings) | Scrotum | Labia majora |
| **Urogenital sinus** (Phallic part) | Penile urethra | Vestibule of vagina |

### Congenital Anomalies of the Penis
Errors during the complex morphological processes of penile development can lead to various congenital anomalies:
*   **[[Hypospadias]]:** A relatively common anomaly (approx. 1 in 250 male births) resulting from the partial or complete failure of the urethral folds to fuse. This leaves an abnormal urethral opening on the ventral surface of the penis.
*   **[[Epispadias]]:** A much rarer defect where the urethra opens on the dorsal surface of the penis. It is believed to occur when the genital tubercle develops too far caudally and is frequently associated with ectopia vesicae (exstrophy of the bladder).
*   **[[Phimosis]]:** The opening of the prepuce remains too narrow to be retracted over the glans penis.
*   **Agenesis of penis:** The entire penis is absent, typically due to the failure of the genital tubercle to develop.
*   **Bifid penis or Double penis:** Occurs if the genital tubercle splits or fails to properly fuse in the midline into a single phallic structure.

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
