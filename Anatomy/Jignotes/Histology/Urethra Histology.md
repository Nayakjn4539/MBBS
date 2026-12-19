---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 134
---

# Urethra Histology

### Histology of the Urethra

The [[urethra]] is a fibromuscular tube that serves as the terminal part of the urinary system, conveying urine from the [[urinary bladder]] to the exterior. In males, it also serves as a conduit for semen. Due to the anatomical and functional differences between sexes, the histological features of the [[male urethra]] and [[female urethra]] are distinctly different.

> [!warning] Diagram Alert
> Cross-sectional histology of male and female urethra highlighting the transition of epithelial linings and surrounding muscle layers

---

### Male Urethra

The male urethra is divided anatomically and histologically into three distinct parts: the prostatic urethra, the membranous urethra, and the spongy urethra (or penile urethra). The wall consists of three main layers: the mucosa, the submucosa, and the muscle coat.

#### 1. Mucosal Layer
The epithelial lining of the male urethra exhibits a gradual transition along its length, which is a high-yield examination point:
*   **Intramural urethra and Proximal Prostatic Urethra:** Lined by typical urothelium ([[transitional epithelium]]). 
*   **Distal Prostatic Urethra and Membranous Urethra:** The epithelium changes below the openings of the ejaculatory ducts to a pseudostratified columnar epithelium or [[stratified columnar epithelium]]. 
*   **Spongy Urethra (Penile Urethra):** Most of this segment is lined by pseudostratified columnar epithelium. 
*   **Distal End (near the external urethral orifice):** The epithelium transitions to [[stratified squamous epithelium]].

**Specialized Mucosal Features:**
*   **Urethral Glands (Glands of Littre):** Branching tubular mucus-secreting glands are widely distributed, especially on the dorsal aspect of the spongy urethra. They secrete protective, lubricating mucus.
*   **Urethral Lacunae:** The mucosa contains small pit-like recesses called lacunae that house the openings of the urethral glands.
*   **Lacuna Magna:** This is a single, notably large recess located on the roof of the navicular fossa.

> **Mnemonic:** For the transition of epithelium in the male urethra, remember **T-P-S** (Like "Testing Prostate Sensitivity")
> **T**ransitional (Proximal) $\rightarrow$ **P**seudostratified/Stratified Columnar (Middle) $\rightarrow$ **S**tratified Squamous (Distal).

#### 2. Submucosa
*   Consists of [[loose connective tissue]].
*   It is highly vascular and supports the overlying epithelium.

#### 3. Muscle Coat
*   The smooth muscle of the urethra is arranged as an **inner longitudinal layer** and an **outer circular layer**.
*   At the terminal part, the urethra is surrounded by circularly disposed striated muscle fibers that form the external urethral sphincter.

---

### Female Urethra

The female urethra is significantly shorter than the male counterpart and corresponds developmentally to the prostatic urethra of the male. 

#### 1. Mucosal Layer
*   **Proximal Part:** Lined by urothelium (transitional epithelium), identical to the lining of the neck of the urinary bladder.
*   **Distal Part:** The epithelium abruptly transitions into a non-keratinized stratified squamous epithelium.
*   **External Urethral Orifice:** The epithelium becomes keratinized stratified squamous epithelium as it merges with the skin of the vaginal vestibule.

#### 2. Lamina Propria / Submucosa
*   Forms a bulky, well-vascularized layer of loose fibroelastic connective tissue.
*   Contains an abundance of thin-walled venous plexuses (which simulate erectile tissue).
*   Contains numerous elastic fibers oriented both longitudinally and circularly around the tube.
*   A fine nerve plexus, derived from sensory branches of the pudendal nerves, is present within this layer.

#### 3. Muscle Coat
*   Contains smooth muscle fibers arranged in an inner longitudinal layer and an outer circular layer.
*   Striated muscle fibers surround the membranous portion forming the external urethral sphincter.

---

### Histological Comparison Table: Male vs. Female Urethra Epithelium

| Anatomical Segment | Male Urethra Epithelium | Female Urethra Epithelium |
| :--- | :--- | :--- |
| **Proximal Part** | Transitional epithelium (Proximal Prostatic) | Transitional epithelium |
| **Middle Part** | Pseudostratified columnar epithelium (Membranous/Spongy) | Non-keratinized stratified squamous epithelium |
| **Distal Part / Orifice** | Stratified squamous epithelium | Keratinized stratified squamous epithelium |
| **Glands Present** | Glands of Littre (Mucus) | Paraurethral glands / Mucus cells |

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
