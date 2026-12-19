---
status: pending
tags: []
subject: Pathology
topic: Gram-Negative Bacterial Infections
up: 281
---

# Pertusis

### **Pertussis (Whooping Cough)**

**Overview and Aetiology**
*   Caused by [[Bordetella pertussis]], a highly communicable Gram-negative bacterium.
*   It is the causative agent of [[Pertussis]], commonly known as Whooping cough.

**Clinical Features**
*   The illness is classically characterised by paroxysms of violent coughing.
*   The coughing spell is typically followed by a loud inspiratory "whoop" as the patient desperately gasps for air.
*   Coughing spells can be exceptionally prolonged, lasting for up to 10 weeks.
*   **High-Risk Group:** Infants younger than 1 year of age are at the highest risk of death. Worldwide, the disease causes >160,000 deaths annually in children younger than 5 years of age.

**Pathogenesis and Morphology**
*   The bacteria display a strong tropism for the ciliated cells of the respiratory tract.
*   Histologically, the infection is characterised by a "haze" of bacilli that become intimately entangled with the cilia of the bronchial epithelial cells.
*   Lipo-oligosaccharide A is a specific antigenic component of the bacterial outer structure that can be targeted for pathological identification.

> [!warning] Diagram Alert
> microscopic view showing a haze of bacilli entangled with the cilia of bronchial epithelial cells

**Laboratory Diagnosis**
*   **Haematology:** Unlike most bacterial infections that present with neutrophilia, a Bordetella pertussis infection is a classic bacterial cause of an absolute lymphocytosis (specifically characterised by mature lymphocytosis).
*   **Molecular Testing:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) is highly sensitive and is the primary diagnostic tool over routine culture.
*   **Bacterial Culture:** Although less sensitive than PCR, bacterial culture confirmation remains critical in outbreak settings because the specificity of PCR assays can be variable.
*   **Immunohistochemistry (IHC):** The entangled bacilli can be definitively highlighted in tissue sections using a monoclonal antibody reactive to the lipo-oligosaccharide A of Bordetella pertussis.

| Diagnostic Modality | Key Findings / Utility |
| :--- | :--- |
| **Peripheral Blood Smear** | Absolute lymphocytosis showing mature lymphocytes. |
| **Polymerase chain reaction** | High sensitivity; primary diagnostic test of choice. |
| **Bacterial culture** | Critical for definitive confirmation during outbreaks due to variable PCR specificity. |
| **[[Immunohistochemistry]]** | Monoclonal antibodies highlight lipo-oligosaccharide A on the bacilli. |

**Epidemiology and Vaccination Trends**
*   **Vaccine Shift:** The widespread use of the older whole-cell vaccine initially led to a dramatic decrease in cases. However, due to concerns over side effects, it was largely replaced by the acellular vaccine in the 1990s.
*   **Waning Immunity:** Protection from the acellular vaccine wanes over time.
*   **Current Trends:** Due to this waning immunity, there has been an increased incidence of Pertussis in recent years, even in areas with seemingly satisfactory vaccination rates. Outbreaks are currently observed every 3 to 5 years.
*   **Demographic Shift:** While infants historically bore the brunt of the disease, recent outbreaks primarily affect older children, adolescents, and adults.

**Mnemonic**
To remember the classic presentation and lab findings for Pertussis, remember **"WHOOP"**:
*   **W**hooping cough (characteristic inspiratory gasp)
*   **H**aze of bacilli entangled on cilia
*   **O**lder children/adults are now commonly affected (due to waning immunity)
*   **O**ver 10 weeks of coughing spells 
*   **P**rofound Lymphocytosis / Polymerase chain reaction for diagnosis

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
