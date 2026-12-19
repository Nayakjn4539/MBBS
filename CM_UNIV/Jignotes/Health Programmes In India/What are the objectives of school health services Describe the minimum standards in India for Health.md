---
status: Exam2
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 226
---

# What are the objectives of school health services Describe the minimum standards in India for Health

### **Objectives of School Health Services**

The primary objectives of a school health service program are to ensure the complete physical, mental, and social well-being of the school child. The core objectives include:

1.  <u>**P**romotion</u> of positive health.
2.  <u>**P**revention</u> of diseases.
3.  <u>**E**arly diagnosis</u>, treatment, and follow-up of defects.
4.  <u>**A**wakening</u> health consciousness in children.
5.  <u>**P**rovision</u> of a healthful environment.

> **💡 Mnemonic to remember the Objectives:**
> **P**rinciples **P**rotect **E**very **A**ctive **P**upil 
> (*Promotion, Prevention, Early diagnosis, Awakening, Provision*)

---

### **Minimum Standards for a Healthful School Environment in India**

The school environment heavily influences a child's physical and mental development. The suggested minimum standards in India are:

*   **Location:** Should be centrally situated with proper approach roads. It must be at a fair distance from busy places, cinema houses, factories, railway tracks, and markets. The premises must be fenced and free from hazards.
*   **Site:** Requires 10 acres of land for higher elementary schools and 5 acres for primary schools (with an additional 1 acre per 100 students). Should be on high land, properly drained, and not subject to inundation.
*   **Structure:** As far as possible, nursery and secondary schools should be *single-storied*. Exterior walls should be a minimum of 10 inches thick and heat resistant.
*   **Classroom:** Verandahs should be attached. A classroom should accommodate a **maximum of 40 students**, with a per capita space of **not less than 10 sq. feet**.
*   **Furniture:** Should suit the age group. Single desks and chairs are desirable. Desks must be of the **"minus" type**, and chairs should have proper back-rests to facilitate desk-work.
*   **Doors and Windows:** The combined door and window area should be **at least 25% of the floor space**. Windows should be broad, placed on different walls for cross-ventilation, and ventilators should not be less than 2% of the floor area.
*   **Colour:** Inside walls should be white and periodically white-washed.
*   **Lighting:** Sufficient natural light should be available, *preferably entering from the left*, and never directly from the front.
*   **Water Supply:** Continuous, safe, and potable independent water supply distributed from taps.
*   **Eating Facilities:** A separate room for mid-day meals must be provided. Only approved vendors should be allowed inside premises.
*   **Lavatory:** Separate arrangements for boys and girls. The ratio is **1 urinal per 60 students** and **1 latrine per 100 students**.

> **💡 Mnemonic to remember Environment Standards:**
> **L**ittle **S**tudents **S**hould **C**lassify **F**urniture **D**iligently, **C**atching **L**ight **W**ith **E**very **L**esson.
> *(**L**ocation, **S**ite, **S**tructure, **C**lassroom, **F**urniture, **D**oors/Windows, **C**olour, **L**ighting, **W**ater, **E**ating, **L**avatory)*

---

### **School Health Programme Under Ayushman Bharat**

Under the Ayushman Bharat initiative, the school health program was revamped based on global and national experiences to deliver health promotion and disease prevention directly within the school setting.

#### **Core Human Resources**
*   **Health and Wellness Ambassadors:** Two teachers in every school (preferably 1 male and 1 female) are trained to deliver health promotion information via interesting activities for *one hour every week*.
*   **Health and Wellness Messengers:** The students who imbibe these practices and spread them within their families and society.

#### **Schedule of School Health Activities**

| Frequency | Specific Activities Conducted |
| :--- | :--- |
| **Weekly** | • Classroom transactions by Health & Wellness Ambassadors.<br>• Administration of IFA (Iron and Folic Acid) tablets. |
| **Fortnightly / Monthly** | • Thematic school assemblies.<br>• Question box responses. |
| **Quarterly** | • Thematic Adolescent Health Days (AHDs).<br>• Parent-teacher meetings. |
| **Bi-annual** | • Administration of Albendazole tablets (National Deworming Day). |

#### **Key Components and Services**
1.  **Health Screening (RBSK integration):** Rashtriya Bal Swasthya Karyakram (RBSK) identifies the **4 'D's** (*Defects at birth, Deficiencies, Diseases, Development delays including disability*). Referred students are managed at District Early Intervention Centers (DEIC) for the 0-6 age group, or public health facilities for the 6-18 age group at *zero cost*.
2.  **Deworming:** Conducted on fixed days (10th August and 10th February) via administration of 400mg chewable Albendazole tablets.
3.  **Menstrual Hygiene Management:** Provision of sanitary napkins for adolescent girls in schools. 
4.  **Physical and Mental Fitness:** Incorporating Yoga and meditation classes by the Ambassadors to inculcate lifelong healthy habits.
5.  **Electronic Health Records:** A digital *Student Health Card* is developed to maintain health screening and service access data, integrated with the existing RBSK digital framework.
6.  **Age-Appropriate Health Promotion:** Tailored curriculums:
    *   *Primary School:* Personal safety, hygiene, nutrition, and prevention of vector-borne diseases.
    *   *Middle School:* Puberty, bullying prevention, internet safety, and substance abuse prevention.
    *   *High School:* Sexual & reproductive health, road safety, and violence prevention.

> **🩺 Clinical Relevance:**
> Routine school screening under Ayushman Bharat is vital because detecting subtle issues—like uncorrected refractive errors, early signs of rheumatic heart disease, or mild hearing loss—can drastically alter a child's educational trajectory and prevent irreversible long-term morbidity.

> [!warning] Diagram Alert
> A flowchart depicting the referral pathway of a sick/defective student identified by the School Health and Wellness Ambassador, referred to the Mobile Health Team, and ultimately treated at the District Early Intervention Center (DEIC) or higher public health facility under the RBSK framework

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
