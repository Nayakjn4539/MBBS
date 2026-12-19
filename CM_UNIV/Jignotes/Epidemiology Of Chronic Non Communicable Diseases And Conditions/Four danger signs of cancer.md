---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 225
---

# Four danger signs of cancer

### **<u>Early Warning Signs (Danger Signals) of Cancer</u>**

The early detection of cancer relies heavily on public awareness of its warning signs. While there are several "danger signals" associated with malignancies, if you are asked to list **four**, you can write any of the following most prominent signs:

1. **A lump or hard area** in the breast or testes.
2. **A persistent change** in digestive and bowel habits.
3. **Unexplained loss of weight**. 
4. **Blood loss** from any natural orifice, or excessive/irregular menstrual blood loss.

---

### **<u>Complete List of Cancer Danger Signals</u>**

For a complete exam-ready answer, it is best to know all the recognized warning signals. Cancer organizations globally remind the public of these early signs to motivate them to seek prompt diagnosis and treatment:

| **Category** | **Danger Signal** |
| :--- | :--- |
| *Skin/Surface* | A swelling or sore that does not get better/heal. |
| *Skin/Surface* | A change in a wart or mole. |
| *Tissue* | A lump or hard area in the breast. |
| *Respiratory* | A persistent cough or hoarseness. |
| *Gastrointestinal* | A persistent change in digestive and bowel habits. |
| *Systemic* | Unexplained loss of weight. |
| *Hemorrhagic* | Excessive loss of blood at the monthly period or loss of blood outside the usual dates. |
| *Hemorrhagic* | Blood loss from any natural orifice. |

---

### **<u>Mnemonics for Easy Recall</u>**

To remember the warning signs of cancer, use the globally recognized **CAUTION** acronym. 
*Funny memory hook to remember the word itself: **C**razy **A**liens **U**sually **T**hrow **I**ce **O**n **N**injas!*

*   **<u>C</u>**hange in bowel or bladder habits
*   **<u>A</u>** sore that does not heal
*   **<u>U</u>**nusual bleeding or discharge from any orifice
*   **<u>T</u>**hickening or lump in the breast or elsewhere
*   **<u>I</u>**ndigestion or difficulty in swallowing
*   **<u>O</u>**bvious change in a wart or mole
*   **<u>N</u>**agging cough or hoarseness

---

### **<u>Clinical Relevance in Community Medicine</u>**

*   **Secondary Prevention:** The identification of these danger signals falls under *Secondary Prevention* (early diagnosis and prompt treatment). 
*   **Health Education:** The primary aim of educating the public about these signs is to motivate them to seek early diagnosis. Delays in diagnosis are often attributed to vague clinical symptoms and the silent latency of carcinogenesis. 
*   **Prognosis:** Cancer is a disease where the *first chance to cure is the best chance to cure*. Almost all skin cancers and 80% of cervical cancers are curable if detected and treated early when these warning signs first appear.

> [!warning] Diagram Alert
> Flowchart showing the natural history of cancer progression from the preclinical (asymptomatic) phase to the clinical phase, highlighting the exact point where "danger signals" appear and prompt secondary prevention/screening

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
