---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Bone
up: 950
---

# Epiphyseal Closure

### Overview of Epiphyseal Closure

Epiphyseal closure (or fusion) is the physiological process where the cartilaginous epiphyseal plate (growth plate) is completely replaced by solid bone. This event permanently fuses the epiphysis (the rounded end of a long bone) with the diaphysis (the central shaft), marking the definitive end of longitudinal bone growth. 

> [!warning] Diagram Alert
> Structure of a typical long bone before and after epiphyseal closure showing the diaphysis, epiphysis, marrow cavity, and epiphyseal plate

### Mechanism of Closure

The growth of long bones depends on a delicate balance between cartilage formation and bone tissue replacement (endochondral ossification).
*   **Before Closure:** The epiphyseal plate remains active. Proliferating chondrocytes (cartilage cells) multiply and expand the plate, pushing the epiphysis away from the diaphysis and lengthening the bone. 
*   **During Closure:** As an individual matures, the rate of cartilage proliferation slows down while bone deposition by [[osteoblasts]] continues or accelerates.
*   **After Closure:** The osteoblasts completely overtake the receding cartilage. The epiphyseal plate is obliterated, merging the cortical bone and trabecular bone of the epiphysis and diaphysis. The marrow cavity becomes continuous throughout the bone.

| Feature | Before Epiphyseal Closure | After Epiphyseal Closure |
| :--- | :--- | :--- |
| **Separation** | Epiphysis and diaphysis are separated by cartilage | Completely fused; continuous bone structure |
| **Tissue at Plate** | Active chondrocytes forming new cartilage | Replaced by solid compact bone / spongy bone |
| **Bone Lengthening**| Actively elongating | Completely halted |
| **Marrow Cavity** | Discontinuous between shaft and ends | Continuous marrow cavity |

### Hormonal Regulation

The timing and acceleration of epiphyseal closure are heavily influenced by the body's endocrine system, particularly the sex steroids during puberty. 
*   **[[Testosterone]] and [[Estrogen]]:** Initially, the surge in these gonadal hormones during puberty stimulates both protein deposition and a rapid pubertal growth spurt. 
*   **Fusion Effect:** Following the growth spurt, prolonged exposure to high levels of testosterone and estrogen increases calcium deposition on the bones and eventually forces the **early fusion of the epiphysis** in long bones. 
*   *Mnemonic for Pubertal Bone Changes:* **FUSE** 
    *   **F**ast spurt initially  
    *   **U**ltimate height reached  
    *   **S**ex steroids drive the process  
    *   **E**piphyseal closure ends growth  

### Clinical Significance

*   **Determination of Bone Age:** Clinicians use radiographs (X-rays) of bones (commonly the wrist and hand) to assess the degree of epiphyseal closure. This helps evaluate a child's bone age compared to their chronological age, which is crucial for diagnosing growth abnormalities.
*   **[[Precocious Puberty]]:** Abnormal, early secretion of sex hormones can cause premature epiphyseal closure. While the child may initially be taller than peers due to an early growth spurt, the premature fusion halts growth prematurely, often resulting in a shorter final adult height.
*   **Hypogonadism:** A lack of normal sex steroid production (e.g., eunuchoidism) delays epiphyseal closure, allowing long bones to continue growing for an extended period, which can result in unusually long, disproportionate limbs.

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
