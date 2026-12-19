---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 172
---

# Typhoid vaccine

### **Disease Burden of Typhoid Fever**
[[Enteric fever]] (typhoid) places a massive burden on the Indian subcontinent, which has the highest incidence worldwide (100–450 cases per 1 lakh population/year). The disease predominantly affects young children, with the following age distribution for the incidence:
*   25% of cases occur in children **<4 years of age**
*   30% in children **<2 years of age**
*   10% in children **<1 year of age**

---

### **Types of Typhoid Vaccines**
There are primarily three types of typhoid vaccine available to protect against Salmonella typhi:
1.  **Vi capsular polysaccharide vaccine**: An older, killed injectable vaccine.
2.  **Vi polysaccharide conjugate vaccine** (TCV): A newer, killed injectable vaccine conjugated with a protein carrier (e.g., Tetanus toxoid).
3.  **Ty21a**: A live attenuated oral vaccine.

> [!warning] Diagram Alert
> Classification and types of Typhoid Vaccines with their respective administration routes and age limits

#### **Comparison of Injectable Typhoid Vaccines**
The Vi polysaccharide conjugate vaccine is largely superior to the older Vi capsular polysaccharide vaccine and is currently the preferred choice.

| Feature | Vi capsular polysaccharide vaccine | Vi polysaccharide conjugate vaccine (TCV) |
| :--- | :--- | :--- |
| **Type** | Killed | Killed |
| **Carrier Protein** | None | Conjugated with Tetanus toxoid |
| **Route of Administration**| Intramuscular (IM) | Intramuscular (IM) |
| **Volume** | 0.5 mL | 0.5 mL |
| **Minimum Age** | 2 years and above | 6 months onward |
| **Schedule** | 1st dose at 2 years | Single dose after 6 months |
| **Revaccination** | Every 3 years | Not recommended currently |
| **Efficacy** | ~60% | 70–80% |
| **Long-term Efficacy** | Maximum 3 years | Longer-lasting; no revaccination needed |
| **Immune Response** | T-cell independent (weak booster effect) | T-cell dependent (strong booster effect) |
| **Antibody Titer** | Low | High |
| **Type of Antibodies** | Increased [[IgM]] and decreased [[IgG]] | Increased IgG |
| **Cellular Immunity** | Negative | Positive |
| **Reduction of Carriage** | Poor | Very good |
| **Herd Immunity** | No | Yes |
| **Side Effects** | Mild pain, fever | Mild pain, fever |
| **Limitations** | Not effective <2 years; lacks immune memory; not boostable; no protection against paratyphoid | Costlier |

*Mnemonic:* 
To remember the benefits of the Conjugate vaccine over the Polysaccharide vaccine, remember the **5 C's of Conjugate**:
*   **C**hildren <2 years can take it (starts at 6 months)
*   **C**ellular immunity is activated (T-cell dependent)
*   **C**arriage reduction is very good
*   **C**ommunity protection (Herd immunity) is achieved
*   **C**ost is higher

#### **Live Attenuated Oral Vaccine (Ty21a)**
*   **Type**: [[Combined Vaccines\|Live attenuated vaccine]]
*   **Strain**: Ty21a
*   **Route**: Oral (O)
*   **Dose**: 3 capsules
*   **Efficacy**: ~70%
*   **Storage Temperature**: 2–8°C
*   **Schedule**: Administered in children above 6 years of age; booster required every 3 years.

---

### **IAP 2019 Recommendations for Typhoid Vaccination**
The Indian Academy of Pediatrics (IAP) highly recommends the use of the Typhoid conjugate vaccine (TCV) due to its superior immunogenicity and protection in infants:
*   **Primary Vaccination**: A single dose of TCV (25 μg) is recommended from **6 months of age** routinely.
*   **Coadministration**: An interval of 4 weeks is *not mandatory* between the administration of TCV and the MMR vaccine when given at 9 months or beyond.
*   **Catch-up or Transition**: For a child who has previously received only the Vi capsular polysaccharide vaccine, a single dose of TCV is recommended. However, an interval of at least 4 weeks must be maintained between the two vaccines.
*   **Boosters**: Routine boosters of TCV are **not recommended** as of current guidelines.

---

### **Vaccination Following Typhoid Infection**
If a child has a suspected or confirmed episode of enteric fever (typhoid), vaccination is still required because natural infection does not guarantee lifelong immunity. 
*   The child should be vaccinated **4 weeks after recovery**, provided they have not received a typhoid vaccine in the past 3 years.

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
