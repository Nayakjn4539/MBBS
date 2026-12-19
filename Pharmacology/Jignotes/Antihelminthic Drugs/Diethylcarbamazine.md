---
status: pending
tags: []
subject: Pharmacology
topic: Antihelminthic Drugs
up: 1223
---

# Diethylcarbamazine

### [[Diethylcarbamazine#Diethylcarbamazine|Diethylcarbamazine]] (DEC)

**Diethylcarbamazine** (often formulated as **Diethylcarbamazine citrate**) is a first-line synthetic **antihelminthic drug** specifically utilized for the treatment of various filarial infections. It is highly effective in eliminating circulating **[[Brugia Malayi#Microfilariae|microfilariae]]** and has variable activity against adult worms.

---

#### 1. Clinical Indications & Therapeutic Uses
Diethylcarbamazine is the primary drug of choice for several specific tissue and blood-dwelling nematodes. 

*   **[[Lymphatic Filariasis]]**: Highly effective against both the microfilariae and adult worms of ***[[Wuchereria bancrofti]]*** and ***[[Brugia malayi]]***. 
*   **Loiasis**: The definitive drug of choice for treating infections caused by the African eye worm, ***[[Loa loa]]***.
*   **[[Onchocerciasis]] (River Blindness)**: Historically used against ***[[Onchocerca volvulus]]***, though it is now primarily replaced by **[[Ivermectin]]** due to the extreme severity of the DEC-induced inflammatory response in these patients. 

| Pathogen | Disease | Utility of Diethylcarbamazine |
| :--- | :--- | :--- |
| ***Wuchereria bancrofti*** | **Lymphatic filariasis** | Primary treatment |
| ***Brugia malayi*** | **Lymphatic filariasis** | Primary treatment |
| ***Loa loa*** | **Loiasis** | Drug of choice |
| ***Onchocerca volvulus*** | **Onchocerciasis** | Used with extreme caution; high risk of severe systemic reaction |

---

#### 2. Combination Therapy in Mass Drug Administration (MDA)
To combat global filarial endemics, Diethylcarbamazine is widely utilized in large-scale public health initiatives.
*   **IDA Regimen**: The World Health Organization recommends the "IDA" combination for the rapid elimination of **lymphatic filariasis** in certain endemic areas. 
    *   **I** = **Ivermectin**
    *   **D** = **Diethylcarbamazine**
    *   **A** = **[[Albendazole]]**

---

#### 3. Important Adverse Effects: The Mazzotti Reaction
While the direct toxicity of Diethylcarbamazine is generally mild (transient **nausea**, **dizziness**, and **headache**), the *indirect* toxicity related to parasite death is a major clinical concern.

**Mazzotti Reaction**: A dangerous, potentially life-threatening systemic inflammatory syndrome.
*   **Pathogenesis**: Triggered by the massive release of antigens from dying **microfilariae** (especially prominent when treating **onchocerciasis** or heavy infections of *Loa loa*). 
*   **Clinical Manifestations**:
    1.  **[[Fever]]** and **malaise**
    2.  Intense **pruritic rash**
    3.  **Lymph node swelling** (tender lymphadenopathy)
    4.  **[[Pulmonary Eosinophilia|Eosinophilia]]**
    5.  **Arthralgia**
    6.  Cardiovascular collapse (**[[tachycardia]]** and **[[Postural Hypotension|hypotension]]**)
    7.  Potentially permanent ocular damage (**[[blindness]]**) in *Onchocerca* infections.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of the Mazzotti reaction, starting from Diethylcarbamazine administration, leading to rapid microfilariae death, massive antigen release, and the subsequent cascade of systemic inflammatory and cardiovascular responses

---

#### 4. Easy to Remember Mnemonic
To remember the specific parasites targeted by **Diethylcarbamazine**, use the mnemonic **DEC** targets the **BOWL**:

*   **B** – ***Brugia malayi***
*   **O** – ***Onchocerca volvulus*** *(Caution: Causes Mazzotti reaction!)*
*   **W** – ***Wuchereria bancrofti***
*   **L** – ***Loa loa***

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
