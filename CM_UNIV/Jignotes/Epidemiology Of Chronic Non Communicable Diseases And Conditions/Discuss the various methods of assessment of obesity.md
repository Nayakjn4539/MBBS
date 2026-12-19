---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 200
---

# Discuss the various methods of assessment of obesity

### Assessment of Obesity 

Obesity assessment requires precise measurements and reference standards to differentiate between normal variation and pathological fat accumulation. The methods can be broadly classified into simple anthropometric indices, subcutaneous fat measurements, abdominal fat measurements, and advanced biophysical methods.

#### 1. Body Weight
While widely used, simple body weight is not an accurate measure of excess fat because it cannot distinguish between fat mass and muscle mass. 
*   **Epidemiological Cut-offs:** It is conventional to accept **+2 Standard Deviations (SD)** from the median weight-for-height as *overweight*, and **+3 SD** as *obesity*.

#### 2. Anthropometric Indices (Height & Weight Based)


#### 3. Measurement of Subcutaneous Fat (Skinfold Thickness)


> [!warning] Diagram Alert
> Anatomical illustration showing the four specific sites for measuring skinfold thickness (biceps, mid-triceps, subscapular, and suprailiac) using Harpenden calipers.

#### 4. Measurement of Regional / Abdominal Fat Accumulation
Abdominal (central/android) obesity carries a much higher risk of metabolic and cardiovascular complications than peripheral (gynoid) obesity. 

*   **Waist Circumference (WC):** Measured at the midpoint between the lower border of the rib cage and the iliac crest. It is an approximate index of intra-abdominal fat mass and total body fat.
    *   *Global Cut-offs:* Men > 102 cm, Women > 88 cm.
    *   *Indian Cut-offs:* Men > 90 cm, Women > 80 cm.
*   **Waist-Hip Ratio (WHR):** Indicates abdominal fat accumulation. 
    *   *Obesity Cut-offs:* **> 1.0** in men and **> 0.85** in women.
*   **Waist-Height Ratio (WHtR):** WHO has declared WHtR as the *best indicator of cardiovascular risk*. 
    *   It is uniquely age, sex, and ethnicity-independent.
    *   *Cut-off:* **> 0.5** indicates an increased cardiovascular risk.



---

**🩺 Clinical Relevance:**
*Obesity is not just a cosmetic issue; the distribution of fat dictates the risk of systemic diseases. Central/intra-abdominal fat (Android "Apple" shape) is highly metabolically active. It has higher blood flow, more cortisol/androgen receptors, and releases free fatty acids directly into the portal circulation towards the liver. This directly contributes to **Insulin Resistance Syndrome (Syndrome X)**, dyslipidemia, Type 2 Diabetes Mellitus, and premature coronary heart disease (CHD). Gynoid "Pear" shaped obesity (thighs and buttocks) is generally considered less metabolically dangerous.*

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
