from django.core.management.base import BaseCommand
from articles.models import save_article, detect_category

SAMPLE_ARTICLES = [
    {
        'article_id': 'cricket_001',
        'title': 'India Wins the ODI Series Against Australia',
        'content': 'The Indian cricket team won the ODI series against Australia by 3-1. Batsman Rohit Sharma scored a brilliant century while bowler Jasprit Bumrah took 4 wickets in the final match. The innings was praised by fans worldwide.',
    },
    {
        'article_id': 'cricket_002',
        'title': 'IPL 2025 Season Kicks Off with Record Viewership',
        'content': 'The IPL 2025 season started with record-breaking viewership. Mumbai Indians faced Chennai Super Kings in the opening match. The test match quality cricket on display impressed fans. Several young bowlers and batsmen made their IPL debut.',
    },
    {
        'article_id': 'sports_001',
        'title': 'Federer Announces Comeback at Wimbledon Tennis Tournament',
        'content': 'Roger Federer announced his comeback at the Wimbledon tennis tournament. The legendary athlete has been training hard for the championship. Fans across the world are excited to see him compete for the medal once again.',
    },
    {
        'article_id': 'sports_002',
        'title': 'Olympic Basketball Team Wins Gold Medal',
        'content': 'The national basketball team won the gold medal at the Olympic championship. The athlete of the year award was given to the team captain. The tournament saw fierce competition from 16 countries.',
    },
    {
        'article_id': 'school_001',
        'title': 'New Exam Pattern Introduced for Grade 10 Students',
        'content': 'The principal announced a new exam pattern for grade 10 students. Teachers will now assign project-based homework instead of traditional tests. The classroom experience is expected to improve with this change. Students welcomed the new approach.',
    },
    {
        'article_id': 'school_002',
        'title': 'Annual School Science Fair Draws Huge Crowd',
        'content': 'The annual school science fair was a huge success this year. Students from every grade participated with innovative projects. Teachers and the principal praised the effort put in by each student. Homework assignments related to science increased after the event.',
    },
    {
        'article_id': 'college_001',
        'title': 'University Launches New AI Degree Program',
        'content': 'The university announced a new degree program in Artificial Intelligence starting next semester. The campus will have a dedicated AI lab for students. Professors from top institutions will deliver lectures. Graduation requirements include a research project.',
    },
    {
        'article_id': 'college_002',
        'title': 'College Campus Fest Attracts Thousands of Students',
        'content': 'The annual college campus fest attracted thousands of students this year. The university organized lectures, workshops, and cultural events. Professors encouraged students to attend the graduation ceremony and semester-end exhibitions.',
    },
    # ── Technology ──
    {
        'article_id': 'technology_001',
        'title': 'OpenAI Releases New Artificial Intelligence Model',
        'content': 'OpenAI released its latest artificial intelligence model that outperforms all previous software benchmarks. The technology startup announced the model will be available via cloud API. Cybersecurity experts are studying the robot automation capabilities it introduces. Smartphone integration is expected by next quarter.',
    },
    {
        'article_id': 'technology_002',
        'title': 'New Smartphone with Advanced Hardware Launched',
        'content': 'A leading technology company launched a new smartphone with cutting-edge hardware features. The gadget includes an AI-powered camera, cloud storage integration, and enhanced cybersecurity features. Software developers are excited about the new robot-assisted development tools bundled with the device.',
    },
    # ── Health ──
    {
        'article_id': 'health_001',
        'title': 'New Vaccine Approved for Common Respiratory Disease',
        'content': 'The health ministry approved a new vaccine for a widespread respiratory disease. Doctors at leading hospitals welcomed the medicine as a breakthrough. The surgery rate for severe cases is expected to drop significantly. Fitness and wellness experts also recommend the vaccine for high-risk individuals.',
    },
    {
        'article_id': 'health_002',
        'title': 'Study Links Daily Fitness Routine to Better Mental Health',
        'content': 'A new study published by top doctors confirms that a daily fitness routine significantly improves mental health. The research conducted across 10 hospitals found that wellness programs reduce the need for medicine in mild cases. Patients who exercised regularly reported fewer disease symptoms.',
    },
    # ── Politics ──
    {
        'article_id': 'politics_001',
        'title': 'General Election Results Announced by Government',
        'content': 'The government announced the results of the general election. The ruling party won a majority in parliament with a strong vote share. The president congratulated the new minister and called for democratic unity. New policy reforms are expected to be introduced in the senate next month.',
    },
    {
        'article_id': 'politics_002',
        'title': 'New Education Policy Approved by Parliament',
        'content': 'Parliament passed a landmark education policy after weeks of debate. The minister of education said the policy focuses on democracy and equal access. Government schools will receive increased funding under the new vote-backed plan. The senate approved the bill with a large majority.',
    },
    # ── Business ──
    {
        'article_id': 'business_001',
        'title': 'Stock Market Hits Record High Amid Strong Economy',
        'content': 'The stock market reached a record high today driven by strong economy indicators. Business analysts say investor confidence is at a peak. Several startups reported massive revenue growth this quarter. Finance experts recommend diversified investment strategies to maximize profit.',
    },
    {
        'article_id': 'business_002',
        'title': 'Young Entrepreneur Raises Millions for Green Energy Startup',
        'content': 'A young entrepreneur raised millions in investment for a green energy startup. The business plan focuses on sustainable finance and reducing carbon emissions. Analysts predict strong revenue and profit margins within two years. The stock of related companies rose sharply following the announcement.',
    },
    # ── Entertainment ──
    {
        'article_id': 'entertainment_001',
        'title': 'Blockbuster Movie Breaks Box Office Records Worldwide',
        'content': 'The latest blockbuster film broke box office records in its opening weekend. The actor and actress duo received widespread praise for their performances. The movie award season is expected to be dominated by this film. Music from the album released alongside the movie topped charts globally.',
    },
    {
        'article_id': 'entertainment_002',
        'title': 'Celebrity Singer Announces World Concert Tour',
        'content': 'A top celebrity singer announced a world concert tour starting next month. The music album released last week has already gone platinum. Fans are excited as the actor turned musician will perform live in 30 cities. Award nominations for best album and best film score are also expected.',
    },
    # ── General ──
    {
        'article_id': 'general_001',
        'title': 'City Council Approves New Public Park Development',
        'content': 'The city council has approved the development of a new public park in the downtown area. The project will take 18 months to complete and will include walking trails, a playground, and a community garden.',
    },
    {
        'article_id': 'general_002',
        'title': 'Local Farmers Market Opens for the Season',
        'content': 'The local farmers market opened for the season this weekend, drawing large crowds. Vendors offered fresh produce, homemade goods, and artisan crafts. The market will run every Saturday morning through October.',
    },
]


class Command(BaseCommand):
    help = 'Seed the MongoDB articles collection with sample data'

    def handle(self, *args, **kwargs):
        for article in SAMPLE_ARTICLES:
            category = detect_category(article['title'], article['content'])
            save_article(article['article_id'], article['title'], article['content'], category)
            self.stdout.write(f"  Saved [{category}] → {article['title']}")
        self.stdout.write(self.style.SUCCESS(f'\nDone! {len(SAMPLE_ARTICLES)} articles seeded.'))
