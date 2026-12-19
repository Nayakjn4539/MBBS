---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 254
---

# Post – coital contraception

### **<u>Post-Coital Contraception (Emergency Contraception)</u>**

Post-coital or emergency contraception (EC) refers to contraceptive measures that, if taken after sexual intercourse, may prevent an unwanted pregnancy. It acts primarily by delaying or preventing ovulation, or by preventing fertilization and implantation. 

**Indications for Emergency Contraception:**
*   Unprotected sexual intercourse.
*   Sexual assault or rape.
*   Contraceptive failure (e.g., slipped/broken condom, complete dislodgement of IUD).
*   Missing 3 or more consecutive combined oral contraceptive pills (OCPs) or missing a progestogen-only pill by > 3 hours.
*   Miscalculation of the "safe period" in natural family planning.

---

### **<u>Methods of Post-Coital Contraception</u>**



---

### **<u>Comparison of Emergency Contraceptive Regimens</u>**

| Method | Drug / Device | Dosage / Administration | Maximum Time Frame |
| :--- | :--- | :--- | :--- |
| **LNG-Only** | Levonorgestrel | 1.5 mg stat *OR* 0.75 mg 12-hours apart | 72 hours |
| **Yuzpe Regimen** | Combined OCPs | 4 pills (30mcg) stat & 4 pills after 12 hrs | 72 hours |
| **Antiprogestogen**| Mifepristone | 10 mg single dose | 72 hours |
| **SPRM** | Ulipristal Acetate | 300 mg single dose | 120 hours (5 days) |
| **IUD** | Copper-T | Single intrauterine insertion | 120 hours (5 days) |

---

### **<u>Side Effects</u>**
*   **Nausea:** The *most common* side effect (highest in the Yuzpe regimen, significantly lower with LNG-only pills).
*   Vomiting.
*   Spotting or irregular bleeding.
*   Fatigue, headache, dizziness, and breast tenderness.
*   *Note:* Symptoms generally resolve within 24 hours.

---

### **<u>Funny & Useful Mnemonic</u>**
To easily remember the choices available for Emergency Contraception, remember:
**"LUCY'S M**ishap"
*   **L** - **L**evonorgestrel (1.5 mg single dose)
*   **U** - **U**lipristal Acetate (up to 5 days)
*   **C** - **C**opper IUD (most effective, up to 5 days)
*   **Y** - **Y**uzpe Regimen (Combined OCPs)
*   **M** - **M**ifepristone 

---

### **<u>Clinical Relevance</u>**
*   **Vomiting Protocol:** If a woman vomits *within 2 hours* of taking an oral emergency contraceptive pill (like LNG), the dose is considered lost, and she must take a replacement dose immediately. An antiemetic (like Metoclopramide) can be given 30 minutes prior to the replacement dose to prevent recurrent vomiting.
*   **Not an Abortifacient:** ECPs are strictly *contraceptives*, not abortifacients. They act prior to implantation. If implantation of the fertilized egg has already occurred, ECPs (like LNG and Yuzpe) will not disrupt an ongoing pregnancy.
*   **Routine Use Warning:** Emergency contraceptive pills should *never* be recommended as a regular family planning method because their continuous failure rate is much higher compared to standard OCPs or IUDs, and they heavily disrupt the menstrual cycle. 

> [!warning] Diagram Alert
> A flowchart demonstrating the clinical triage of a female presenting after unprotected intercourse: assessing time elapsed (<72 hours vs 72-120 hours), patient eligibility for IUD insertion, and the step-by-step prescription of hormonal vs. physical emergency contraception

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
