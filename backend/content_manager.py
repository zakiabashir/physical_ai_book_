"""
Content management utilities for the Physical AI Book
"""
import os
import sys
import yaml
import frontmatter
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime

class ContentManager:
    """Manages book content structure and metadata"""

    def __init__(self, content_dir: str = "../frontend/docs"):
        self.content_dir = Path(content_dir)
        self.chapters = self._load_chapter_structure()

    def _load_chapter_structure(self) -> Dict:
        """Load the chapter structure from YAML config"""
        chapters = {
            1: {
                "title": "Physical AI Foundations",
                "slug": "physical-ai-foundations",
                "lessons": [1, 2, 3]
            },
            2: {
                "title": "Core Robotics Systems",
                "slug": "core-robotics-systems",
                "lessons": [1, 2, 3]
            },
            3: {
                "title": "AI-Robot Intelligence",
                "slug": "ai-robot-intelligence",
                "lessons": [1, 2, 3]
            },
            4: {
                "title": "Humanoid Robot Applications",
                "slug": "humanoid-robot-applications",
                "lessons": [1, 2, 3, 4]
            }
        }
        return chapters

    def get_lesson_metadata(self, chapter: int, lesson: int) -> Dict:
        """Extract metadata from a lesson file"""
        lesson_path = self.content_dir / f"chapter-{chapter}" / f"lesson-{lesson}.mdx"

        if not lesson_path.exists():
            return {"error": f"Lesson {chapter}-{lesson} not found"}

        with open(lesson_path, 'r', encoding='utf-8') as f:
            post = frontmatter.load(f)

        metadata = dict(post.metadata)
        metadata['path'] = str(lesson_path)
        metadata['word_count'] = len(post.content.split())
        metadata['last_modified'] = datetime.fromtimestamp(
            lesson_path.stat().st_mtime
        ).isoformat()

        return metadata

    def generate_sitemap(self) -> List[Dict]:
        """Generate sitemap entries for all content"""
        sitemap = []

        # Add introduction
        intro_path = self.content_dir / "introduction.md"
        if intro_path.exists():
            sitemap.append({
                "url": "https://physical-ai-book-hacka-mges.vercel.app/introduction",
                "lastmod": datetime.fromtimestamp(intro_path.stat().st_mtime).isoformat(),
                "priority": "1.0"
            })

        # Add all lessons
        for chapter_num, chapter_info in self.chapters.items():
            for lesson_num in chapter_info['lessons']:
                metadata = self.get_lesson_metadata(chapter_num, lesson_num)
                if 'error' not in metadata:
                    url_path = f"/chapter-{chapter_num}/lesson-{lesson_num}"
                    sitemap.append({
                        "url": f"https://physical-ai-book-hacka-mges.vercel.app{url_path}",
                        "lastmod": metadata.get('last_modified'),
                        "priority": "0.8"
                    })

        return sitemap

    def validate_structure(self) -> Dict:
        """Validate the content structure"""
        results = {
            "valid": True,
            "errors": [],
            "warnings": [],
            "stats": {
                "total_lessons": 0,
                "chapters_found": 0
            }
        }

        # Check chapter directories exist
        for chapter_num in self.chapters.keys():
            chapter_path = self.content_dir / f"chapter-{chapter_num}"
            if not chapter_path.exists():
                results["errors"].append(f"Chapter {chapter_num} directory missing")
                results["valid"] = False
            else:
                results["stats"]["chapters_found"] += 1

                # Check lessons
                for lesson_num in self.chapters[chapter_num]['lessons']:
                    lesson_path = chapter_path / f"lesson-{lesson_num}.mdx"
                    if not lesson_path.exists():
                        results["errors"].append(f"Lesson {chapter_num}-{lesson_num} missing")
                        results["valid"] = False
                    else:
                        results["stats"]["total_lessons"] += 1

                        # Check lesson has metadata
                        metadata = self.get_lesson_metadata(chapter_num, lesson_num)
                        if not metadata.get('title'):
                            results["warnings"].append(
                                f"Lesson {chapter_num}-{lesson_num} missing title"
                            )

        return results

    def generate_reading_order(self) -> List[Dict]:
        """Generate the recommended reading order"""
        order = []

        # Start with introduction
        order.append({
            "type": "introduction",
            "title": "Welcome to Physical AI & Humanoid Robotics",
            "path": "/introduction",
            "estimated_minutes": 15
        })

        # Add chapters and lessons
        for chapter_num, chapter_info in self.chapters.items():
            order.append({
                "type": "chapter_start",
                "chapter": chapter_num,
                "title": f"Chapter {chapter_num}: {chapter_info['title']}",
                "path": f"/category/{chapter_info['slug']}"
            })

            for lesson_num in chapter_info['lessons']:
                metadata = self.get_lesson_metadata(chapter_num, lesson_num)
                if 'error' not in metadata:
                    order.append({
                        "type": "lesson",
                        "chapter": chapter_num,
                        "lesson": lesson_num,
                        "title": metadata.get('title', f"Lesson {chapter_num}.{lesson_num}"),
                        "path": f"/chapter-{chapter_num}/lesson-{lesson_num}",
                        "estimated_minutes": 30
                    })

        return order

    def export_content_index(self) -> Dict:
        """Export a complete index of all content for search"""
        index = {
            "generated_at": datetime.now().isoformat(),
            "version": "1.0",
            "content": []
        }

        for chapter_num, chapter_info in self.chapters.items():
            for lesson_num in chapter_info['lessons']:
                metadata = self.get_lesson_metadata(chapter_num, lesson_num)
                if 'error' not in metadata:
                    # Read the content
                    lesson_path = Path(metadata['path'])
                    with open(lesson_path, 'r', encoding='utf-8') as f:
                        post = frontmatter.load(f)

                    index['content'].append({
                        "id": f"chapter-{chapter_num}-lesson-{lesson_num}",
                        "chapter": chapter_num,
                        "lesson": lesson_num,
                        "title": metadata.get('title', ''),
                        "description": metadata.get('description', ''),
                        "url": f"/chapter-{chapter_num}/lesson-{lesson_num}",
                        "content": post.content[:500] + "...",  # First 500 chars
                        "tags": metadata.get('tags', []),
                        "word_count": metadata['word_count']
                    })

        return index

if __name__ == "__main__":
    import json

    manager = ContentManager()

    print("=== Content Management Report ===\n")

    # Validate structure
    validation = manager.validate_structure()
    print(f"Structure Valid: {'✅' if validation['valid'] else '❌'}")
    print(f"Chapters: {validation['stats']['chapters_found']}/4")
    print(f"Lessons: {validation['stats']['total_lessons']}/16")

    if validation['errors']:
        print("\nErrors:")
        for error in validation['errors']:
            print(f"  ❌ {error}")

    if validation['warnings']:
        print("\nWarnings:")
        for warning in validation['warnings']:
            print(f"  ⚠️  {warning}")

    # Export content index
    index = manager.export_content_index()
    with open('content_index.json', 'w') as f:
        json.dump(index, f, indent=2)
    print(f"\n✅ Content index exported to content_index.json")

    # Generate sitemap
    sitemap = manager.generate_sitemap()
    print(f"\n✅ Sitemap generated with {len(sitemap)} entries")