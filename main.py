from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

movies = [
 {
 "id": 1,
 "title": "3 Idiots",
 "director": "Rajkumar Hirani",
 "genre": "Comedy Drama",
 "language": "Hindi",
 "release_year": 2009
 },
 {
 "id": 2,
 "title": "Baahubali",
 "director": "S S Rajamouli",
 "genre": "Action Drama",
 "language": "Telugu",
 "release_year": 2015
 }]
class Movie(BaseModel):
    id: int
    title: str
    director: str
    genre: str
    language: str
    release_year: int

@app.get("/movies")
def get_movies():
    return movies
@app.put("/movies/{movie_id}")
def update_movie(movie_id: int, updated_movie: Movie):
    for  exist_movie in movies:
        if exist_movie["id"] == movie_id:
            exist_movie.update(updated_movie.model_dump())
            return {"message": "Movie updated successfully"}
    raise HTTPException(status_code=404, detail="Movie not found")