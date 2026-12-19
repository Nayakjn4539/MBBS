---
status: pending
tags: []
subject: Pediatrics
topic: Introduction To Paediatrics
up: 1
---

# History and Evolution of Paediatrics

#### **Ancient Origins**
* Medical care of children has its roots in ancient Indian, Greek, and Chinese systems of health. 
* In Ayurveda, the branch dealing specifically with child health and disease is known as Kaumarabhrtya, which is based on the Kashyap Samhita.
* The health care of children is also described in classical texts such as the Charak Samhita and the Sushruta Samhita.

#### **Emergence as a Modern Medical Specialty**
* **19th Century:** Paediatrics took root as a formal discipline in Europe and the United States. Some of the most famous children's hospitals were established during this period.
* The specialty emerged in response to the growing medical awareness that a child is not a miniature adult. Physicians realized that the health problems of children differ significantly from those of adults, and a child's physiological response to disease and stress varies with their age and development.
* **1959:** The United Nations issued the Declaration of the Rights of the Child, articulating the universal presumption that children everywhere have fundamental needs and rights that must be protected.

#### **Evolution of Pediatric Practice (20th Century to Present)**
The focus of pediatric medicine has continuously shifted to address the prevailing health challenges of each era:
* **Early to Mid-20th Century:** A profound improvement in child health occurred with the introduction of vaccines, antibiotic agents, and improved hygienic practices. A better understanding of the role of nutrition led to the establishment of publicly funded well-child clinics for low-income families. 
* **Late 20th Century:** With better control of infectious diseases, attention turned toward a broad spectrum of noninfectious acute and chronic conditions. Remarkable advances were made in the diagnosis and management of childhood leukemia, [[cystic fibrosis]], [[sickle cell disease]], [[congenital heart disease]], genetic defects, and metabolic disorders.
* **The "New Morbidities" (1982-1993):** The field expanded its boundaries to include the prevention, early detection, and management of behavioral, developmental, and psychosocial conditions (e.g., behavioral disorders, school problems, family crises, and child abuse).
* **The "New Morbidities Revisited" (2001):** Reemphasized the need to address environmental and social aspects such as substance abuse, school violence, poverty, homelessness, and the effects of media and divorce on child health.
* **The "'New' New Morbidities" (2010 to Present):** Focus has broadened to deeply integrate the social determinants of health, including adverse childhood experiences (ACEs), toxic stress, allostatic load, and chronic illnesses of lifestyle (e.g., childhood obesity, type-2 diabetes, [[Systemic hypertension|hypertension]]).

#### **Evolution of Paediatrics in India**
* **1928:** The first children's hospital in India, the BJ Hospital for Children in Mumbai, was established.
* **1944:** The first postgraduate diploma in pediatrics was started at BJ Hospital.
* **1950s:** MD degree programs in pediatrics officially began.
* **Mid-1990s:** Pediatrics became recognized as an independent subject in the MBBS course.
* **Development of Subspecialties:**
  * **1989:** The first DM program in neonatology started at PGIMER, Chandigarh.
  * **2004:** The first DM program in pediatric neurology started at AIIMS, New Delhi.
  * Currently, numerous institutions across the country run DM programs in various pediatric specialties, including pediatric nephrology, pediatric pulmonology, pediatric critical care, pediatric hemato-oncology, pediatric immunology, pediatric cardiology, and pediatric endocrinology.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
